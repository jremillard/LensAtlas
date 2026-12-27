"""US8446520B2/embodiment-1: zoom lens, 8 elements, 4.64 to 10.299 mm, f/2.07 to 2.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14, d16, d18
    1: (4.6402, 2.07, 49.7098, 23.6313, 2.1787, 5.0864, 2.55, 0.881479),
    2: (6.9137, 2.29, None, 11.9638, 2.1453, 6.4956, 3.4626, 0.886723),
    3: (10.2992, 2.65, None, 4.2975, 1.5345, 8.6386, 4.9381, 0.873306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.15959e-04, 1.46087e-07, 2.55385e-10, 0.0),
    2: (-0.894415, 1.56211e-04, -8.50454e-07, -6.9238e-08, 5.41652e-10),
    3: (-1.15758, 9.48348e-05, -1.26303e-07, -2.58189e-09, 0.0),
    6: (-0.575419, -1.53947e-06, -4.49953e-07, -3.3449e-08, 9.5512e-10),
    11: (0.0, -3.56486e-04, -5.33043e-07, -3.91783e-08, 0.0),
    15: (1.37651, -2.07124e-04, -1.43147e-05, 2.83699e-07, -7.5017e-09),
    16: (0.0, 9.63145e-05, -1.13976e-05, 9.43475e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.466, 2.016, (1.68966, 53)),  # 1
        (5.489, 5.034, None),
        (16.023, 2.2, (1.99537, 20.7)),
        (23.3, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (10.055, 1.398, (1.8047, 41)),
        (49.693, 0.933, None),
        (22.053, 1.35, (1.835, 43)),
        (-140.139, 0.4, (1.80518, 25.5)),
        (8.94, d10, None),  # 10
        (8.193, 2.5, (1.68863, 52.8)),
        (-22.844, 0.3, None),
        (14.147, 0.7, (1.72825, 28.3)),
        (6.219, d14, None),
        (9.937, 1.922, (1.51443, 63.3)),  # 15
        (40.882, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
