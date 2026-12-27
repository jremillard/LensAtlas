"""US9602733B2/example-1: zoom lens, 8 elements, 14.54 to 41.84 mm, f/3.96 to 6.84. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.54, 3.96, 41.365, 22.78, 4.82, 7.18),
    2: (30.53, 5.59, None, 5.17, 11.03, 12.44),
    3: (41.84, 6.84, None, 1.3, 14.0, 18.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.04519e-04, 9.46949e-07, 0.0, 0.0),
    8: (0.0, 2.70732e-04, 2.19929e-06, 0.0, 0.0),
    14: (0.0, -1.22363e-05, 4.07279e-06, -2.39287e-07, 4.55669e-09),
    16: (0.0, 8.2566e-06, -1.07341e-07, 3.37348e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.568, 1.0, (1.883, 40.76)),  # 1
        (13.0, 4.7, None),
        (-43.642, 1.0, (1.58313, 59.38)),
        (39.571, 0.3, None),
        (22.024, 2.74, (1.84666, 23.78)),  # 5
        (70.155, d6, None),
        (11.48, 2.62, (1.8061, 40.92)),
        (17.915, 1.5, None),
        (0.0, 1.2, None),  # 9: stop
        (35.545, 1.0, (1.80518, 25.42)),  # 10
        (11.913, 2.88, (1.59201, 67.02)),
        (-16.863, d12, None),
        (-754.403, 1.0, (1.52542, 55.78)),
        (13.413, d14, None),
        (169.036, 3.98, (1.52542, 55.78)),  # 15
        (-27.44, 12.64, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
