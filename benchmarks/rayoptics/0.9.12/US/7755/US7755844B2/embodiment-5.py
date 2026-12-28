"""US7755844B2/embodiment-5: zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.88 to 6.49. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (10.51, 2.88, 40.4, 1.3, 19.3989, 6.0878, 2.5, 0.499727),
    2: (28.192, 4.3, 16.415, 10.8833, 8.1858, 3.3311, 19.4292, 0.497148),
    3: (70.0, 5.75, 6.765, 24.2578, 3.4362, 1.9099, 35.525, 0.49199),
    4: (107.0899, 6.49, 4.45, 29.0793, 1.3, 1.2, 43.7557, 0.488246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.3712, -5.4948e-05, -6.0657e-07, 2.3336e-09, -9.4454e-11),
    21: (-0.0794, -7.3557e-05, -1.0278e-06, 6.5107e-09, -1.348e-10),
    23: (1.4384, 1.4932e-04, 5.1226e-07, -8.8221e-09, 8.9061e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.933, 1.2, (1.84666, 23.78)),  # 1
        (30.54, 4.88, (1.497, 81.54)),
        (243.7557, 0.5, None),
        (52.2061, 3.0, (1.65844, 50.88)),
        (314.5167, d5, None),  # 5
        (400.0, 1.0, (1.80139, 45.45)),
        (11.8775, 3.52, None),
        (-42.8819, 0.85, (1.7725, 49.6)),
        (21.5771, 0.1, None),
        (21.3255, 3.22, (1.8081, 22.76)),  # 10
        (-30.3888, 0.45, None),
        (-22.5541, 0.85, (1.755, 52.32)),
        (243.2082, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (18.2993, 2.37, (1.618, 63.33)),  # 15
        (-30.7489, 0.1, None),
        (29.3039, 2.43, (1.497, 81.54)),
        (-16.1386, 0.8, (1.883, 40.76)),
        (98.65, 1.74, None),
        (-9.2926, 0.9, (1.80139, 45.45)),  # 20
        (-12.426, d21, None),
        (25.3953, 2.73, (1.618, 63.33)),
        (-18.1158, 0.5, None),
        (18.3397, 3.07, (1.603, 65.44)),
        (-20.5837, 1.07, (1.7725, 49.6)),  # 25
        (12.6024, d26, None),
        (31.5264, 2.95, (1.497, 81.54)),
        (-83.3169, 1.3, None),
        (-55.6734, 0.85, (1.755, 52.32)),
        (254.3544, 7.83, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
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
