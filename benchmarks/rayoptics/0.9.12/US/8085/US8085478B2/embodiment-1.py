"""US8085478B2/embodiment-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.94 to 6. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.43, 2.94, 37.59, 13.0, 3.47, 4.19),
    2: (10.97, 5.14, 19.46, 3.3, 11.31, 3.88),
    3: (20.85, 6.0, 10.53, 0.17, 22.59, 3.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.67969, 9.52304e-04, -6.12005e-06, 1.59433e-07, -1.36767e-09, 0.0),
    5: (-1.15224, 1.76183e-03, 3.52146e-05, 1.84936e-06, -6.49465e-08, 1e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.05, (1.84954, 40.1)),  # 1
        (5.155, 1.23, None),
        (7.963, 1.7, (1.94595, 18)),
        (15.503, d4, None),
        (3.83, 1.7, (1.84954, 40.1)),  # 5
        (35.088, 0.5, (1.80518, 25.4)),
        (3.228, 0.8, None),
        (11.664, 0.5, (1.69895, 30.1)),
        (5.759, 2.0, (1.7725, 49.6)),
        (-22.085, 0.5, None),  # 10
        (0.0, d11, None),  # 11: stop
        (19.146, 1.42, (1.6968, 55.5)),
        (-56.741, d13, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
