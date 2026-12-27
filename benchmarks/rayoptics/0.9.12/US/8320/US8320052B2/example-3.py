"""US8320052B2/example-3: zoom lens, 12 elements, 14.18 to 41.19 mm, f/3.57 to 6.37. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d21
    1: (14.18, 3.57, 29.33, 2.32, 5.0),
    2: (24.19, 4.7, 14.72, 2.27, 19.73),
    3: (41.19, 6.37, 1.14, 14.89, 20.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.617, -4.41375e-06, -1.89647e-07, 3.00676e-09, -2.64461e-11, 8.44972e-14),
    10: (-0.225, 4.7243e-05, 4.16369e-07, -9.11347e-10, 1.54017e-10, 0.0),
    17: (-2.601, -1.86279e-04, -1.12042e-06, -8.77066e-08, 6.52665e-10, 0.0),
    18: (9.155, -7.64848e-06, -1.76583e-07, -4.93629e-08, 7.06373e-10, 0.0),
    21: (0.0, 1.11691e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (343.458, 2.7, (1.7725, 49.6)),  # 1
        (22.253, 2.65, None),
        (56.701, 2.32, (1.58313, 59.38)),
        (12.937, 7.41, None),
        (26.735, 2.99, (1.84666, 23.78)),  # 5
        (55.317, d6, None),
        (55.298, 1.8, (1.883, 40.76)),
        (-76.372, 3.72, None),
        (0.0, 1.89, None),  # 9: stop
        (13.655, 4.41, (1.497, 81.54)),  # 10
        (-25.749, 1.07, (1.91082, 35.25)),
        (24.162, 0.54, None),
        (32.987, 1.26, (1.5927, 35.31)),
        (16.457, 0.4, None),
        (9.944, 2.99, (1.51742, 52.43)),  # 15
        (18.029, 3.02, None),
        (23.4, 5.32, (1.497, 81.61)),
        (-70.906, d18, None),
        (715.284, 1.0, (1.834, 37.16)),
        (24.005, 0.8, (1.634, 22.88)),  # 20
        (56.715, d21, None),
        (-60.709, 4.6, (1.7859, 44.2)),
        (-31.188, 10.0, None),
        (0.0, 4.8, (1.51633, 64.14)),
        (0.0, 1.5, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
