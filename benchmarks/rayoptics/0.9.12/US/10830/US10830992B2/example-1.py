"""US10830992B2/example-1: zoom lens, 16 elements, 18.561 to 194.393 mm, f/3.61 to 6.47. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d27, d29
    1: (18.561, 3.61, 0.8, 22.391, 1.41, 3.609, 1.555, 18.56),
    2: (65.746, 5.48, 27.12, 5.71, 7.768, 9.805, 12.369, 15.026),
    3: (194.393, 6.47, 55.203, 1.413, 3.481, 12.474, 20.714, 28.237),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 6.0884124e-20, 2.8326464e-05, 1.1489287e-06, -2.9957092e-07, 5.846726e-10, 7.7494336e-10, -1.7916951e-13, -7.0429475e-13),
    7: (0.0, 3.1609393e-20, 2.9801311e-05, 5.4539706e-07, 3.4300881e-09, -9.2582971e-10, -2.0891091e-09, 4.259275e-11, 5.8027364e-12),
    14: (0.0, 0.0, 2.8066378e-05, -3.4252381e-06, 1.8853685e-07, 1.0121366e-07, -7.9601873e-09, -3.9839618e-10, 3.3051389e-11),
    15: (0.0, 0.0, 6.1678411e-05, -2.9478889e-06, 3.3641935e-07, 8.6043403e-08, -6.073897e-09, -2.7515833e-10, 2.3660643e-11),
    21: (0.0, 0.0, -5.1340861e-05, 2.6767577e-06, 1.9995563e-07, -3.5718992e-08, -2.8828242e-09, 1.2759959e-10, 1.1785166e-11),
    22: (0.0, -7.8958738e-20, 6.3190783e-06, 3.4589922e-06, 1.3626643e-07, -6.1853729e-08, -2.0630871e-10, 2.7289586e-10, -2.0553184e-13),
    26: (0.0, 0.0, -8.1994852e-05, -6.2138338e-06, 2.9069889e-06, 5.8614043e-08, -4.4557451e-08, -2.5187227e-10, 2.0469383e-10),
    27: (0.0, 0.0, -7.6635563e-05, -4.499463e-06, 2.3717541e-06, 2.3574149e-08, -3.2482571e-08, -9.683782e-11, 1.4408906e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.31341, 1.5, (1.64769, 33.79)),  # 1
        (48.39202, 7.086, (1.497, 81.61)),
        (477.38483, 0.15, None),
        (56.81528, 5.128, (1.53775, 74.7)),
        (246.16254, d5, None),  # 5
        (55.36248, 1.4, (1.854, 40.38)),
        (13.70066, 7.02, None),
        (-25.12016, 0.71, (1.56384, 60.67)),
        (16.72513, 4.912, (1.7847, 26.29)),
        (-96.61318, 2.01, None),  # 10
        (-18.06216, 0.7, (1.83481, 42.74)),
        (-31.78051, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (22.13205, 3.0, (1.73077, 40.51)),
        (-362.3444, 0.22, None),  # 15
        (17.38795, 5.855, (1.497, 81.61)),
        (-20.92786, 0.15, None),
        (-44.52809, 0.6, (1.91082, 35.25)),
        (11.32204, 3.082, (1.48749, 70.24)),
        (22.32907, 2.5, None),  # 20
        (17.78291, 4.834, (1.59522, 67.73)),
        (-27.18638, d22, None),
        (63.06222, 2.26, (1.80518, 25.42)),
        (-41.22773, 0.6, (1.83481, 42.74)),
        (16.32477, d25, None),  # 25
        (-39.9046, 1.0, (1.58913, 61.15)),
        (-94.88059, d27, None),
        (-305.20925, 4.318, (1.48749, 70.24)),
        (-29.97475, d29, None),
        (0.0, 2.85, (1.54763, 54.99)),  # 30
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
