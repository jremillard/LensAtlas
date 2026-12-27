"""US8081253B2/example-1: zoom lens, 7 elements, 4.75 to 16.62 mm, f/2.88 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (4.75, 2.88, 39.41, 13.33, 2.3, 3.58),
    2: (7.51, 3.53, None, 6.87, 4.92, 3.64),
    3: (16.62, 5.85, None, 1.2, 14.45, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.28825e-03, -2.87635e-05, 1.43822e-08, 5.28531e-09),
    2: (0.968, 7.51526e-04, 1.29461e-05, -2.77211e-06, -7.8886e-11),
    6: (-2.315, 6.32399e-04, -7.60844e-05, -1.44293e-05, -2.09939e-06),
    7: (0.0, -3.7145e-04, -1.28789e-05, -3.03992e-05, 0.0),
    14: (-3.36, -3.71759e-04, 4.76797e-06, -1.08593e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-31.515, 0.8, (1.8061, 40.92)),  # 1
        (7.0, 2.03, None),
        (9.346, 1.28, (1.92286, 18.9)),
        (16.817, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (4.597, 1.74, (1.58313, 59.38)),
        (-10.331, 0.1, None),
        (7.257, 1.06, (1.804, 46.57)),
        (13.104, 0.5, (1.80518, 25.42)),
        (3.117, d10, None),  # 10
        (-10.0, 0.8, (1.52542, 55.78)),
        (-15.879, 0.1, None),
        (-61.608, 1.61, (1.52542, 55.78)),
        (-7.052, d14, None),
        (0.0, 0.5, (1.54771, 62.84)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
