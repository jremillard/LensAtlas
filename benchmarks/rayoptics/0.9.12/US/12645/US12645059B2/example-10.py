"""US12645059B2/example-10: zoom lens, 14 elements, 16.496 to 34.064 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d17, d20, d23, d25
    1: (16.496, 4.12, 17.546, 2.095, 3.833, 0.598, 15.777),
    2: (24.562, 4.12, 6.471, 1.002, 3.9, 0.734, 27.771),
    3: (34.064, 4.12, 0.125, 0.11, 4.581, 0.801, 41.357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.1781993e-05, -1.109854e-07, 4.2077557e-10, -7.0618851e-13, -2.3675539e-16),
    4: (-0.422185, 5.8385921e-06, -1.4230839e-07, -2.8797201e-10, 4.0260157e-12, -2.1429734e-14),
    11: (0.0, 3.9556716e-05, 1.2858286e-07, 1.6376326e-09, -2.1640449e-11, 2.3220899e-13),
    16: (0.0, -2.3339041e-05, 2.0440868e-08, 1.3738981e-10, -1.1144346e-12, 9.7344375e-15),
    17: (0.0, 4.1227061e-05, -1.5204465e-07, 7.7646911e-10, -2.3987275e-12, 1.7257107e-15),
    24: (0.0, 7.3723028e-05, -2.7845468e-07, 1.0282549e-09, -3.0005939e-12, 4.0419982e-15),
    25: (0.0, 3.496979e-05, -5.175602e-08, -1.116048e-10, 1.8378605e-12, -5.0772592e-15),
}  # fmt: skip


def rows(d8, d17, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.87325, 1.875, (1.8167, 46.33)),  # 1
        (17.34958, 3.761, None),
        (22.01255, 1.754, (1.76346, 51.65)),
        (12.55093, 10.395, None),
        (-34.99436, 1.5, (1.52363, 76.36)),  # 5
        (61.87848, 0.208, None),
        (41.98346, 4.428, (1.90366, 31.34)),
        (-83.91029, d8, None),
        (24.28927, 1.969, (1.93715, 26.32)),
        (13.69615, 2.933, (1.70894, 43.54)),  # 10
        (47.37166, 3.526, None),
        (0.0, 1.503, None),  # 12: stop
        (37.8075, 0.376, (1.88846, 38.4)),
        (14.92833, 6.33, (1.497, 81.54)),
        (-28.49195, 0.993, None),  # 15
        (61.4656, 6.169, (1.51633, 64.06)),
        (-14.9984, d17, None),
        (74.99379, 2.814, (1.92286, 18.9)),
        (-44.55694, 1.034, (1.8219, 36.75)),
        (16.966, d20, None),  # 20
        (60.70717, 7.882, (1.59522, 67.73)),
        (-16.52949, 0.8, (1.91693, 33.82)),
        (69.99328, d23, None),
        (-1657.91238, 4.92, (1.55332, 71.68)),
        (-38.16818, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
