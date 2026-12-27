"""US10830992B2/example-2: zoom lens, 16 elements, 18.549 to 194.273 mm, f/3.61 to 6.43. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d27, d29
    1: (18.549, 3.61, 0.8, 23.091, 1.402, 3.448, 1.548, 18.059),
    2: (65.706, 5.58, 26.073, 6.231, 6.582, 7.369, 15.478, 16.832),
    3: (194.273, 6.43, 53.559, 1.439, 2.087, 12.095, 20.112, 31.176),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 1.4872458e-20, 9.988095e-06, 1.0183724e-06, -1.3595997e-07, 2.4135596e-09, 1.8300736e-10, -5.544172e-12, -3.7447432e-16),
    7: (0.0, -1.5804696e-20, 7.273612e-06, 9.1467469e-07, -5.6732135e-08, 5.0591126e-09, -4.563319e-10, 3.0779628e-11, 1.2345846e-12),
    16: (0.0, 0.0, 6.456128e-06, -1.3805838e-06, 5.0858641e-08, 2.0486473e-08, -1.416004e-09, -6.807602e-11, 5.7894643e-12),
    17: (0.0, -5.9219054e-20, 6.8506153e-05, 2.3334448e-08, -4.2891278e-07, 3.4189402e-08, -1.172877e-09, -8.4177376e-11, 9.293799e-12),
    21: (0.0, 3.9479369e-20, -6.4459157e-05, 4.8073849e-06, -3.3875873e-07, -5.8082826e-08, 3.6898225e-09, 1.9062263e-10, -8.4962899e-12),
    22: (0.0, 0.0, 1.9607623e-05, 4.4354601e-06, -2.3548343e-07, -6.1152334e-08, 3.5717402e-09, 2.6590608e-10, -1.1516071e-11),
    26: (0.0, 0.0, -2.5669774e-05, 3.5513019e-06, 7.2615198e-07, -1.3248243e-07, -9.7776723e-09, 7.5444907e-10, 3.5388901e-11),
    27: (0.0, 0.0, -1.7288557e-05, 3.2501027e-06, 4.2668168e-07, -8.6652444e-08, -7.6715578e-09, 4.4569658e-10, 3.884424e-11),
}  # fmt: skip


def rows(d5, d12, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.36116, 1.5, (1.64769, 33.79)),  # 1
        (48.66208, 7.184, (1.497, 81.61)),
        (624.11772, 0.15, None),
        (55.667, 5.285, (1.53775, 74.7)),
        (251.45782, d5, None),  # 5
        (73.69591, 1.4, (1.854, 40.38)),
        (14.22386, 7.396, None),
        (-24.86145, 0.71, (1.56384, 60.67)),
        (18.18643, 4.958, (1.7847, 26.29)),
        (-68.2282, 1.87, None),  # 10
        (-19.14171, 0.7, (1.83481, 42.74)),
        (-34.55352, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (19.48184, 3.286, (1.72047, 34.71)),
        (-3912.53507, 0.15, None),  # 15
        (17.7743, 4.284, (1.497, 81.61)),
        (-35.22151, 0.15, None),
        (-59.85628, 0.6, (1.85025, 30.05)),
        (11.59025, 3.066, (1.51823, 58.9)),
        (18.47849, 2.5, None),  # 20
        (16.06916, 5.99, (1.497, 81.61)),
        (-20.77514, d22, None),
        (57.40271, 2.494, (1.80809, 22.76)),
        (-33.34983, 0.6, (1.8515, 40.78)),
        (17.26158, d25, None),  # 25
        (-51.63355, 1.0, (1.854, 40.38)),
        (-427.82387, d27, None),
        (-303.58843, 4.753, (1.48749, 70.24)),
        (-26.8705, d29, None),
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
