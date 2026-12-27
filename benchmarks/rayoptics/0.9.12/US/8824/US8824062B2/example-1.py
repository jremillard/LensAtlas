"""US8824062B2/example-1: zoom lens, 20 elements, 8.03 to 138.9 mm, f/1.85 to 2.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20
    1: (8.03, 1.85, 0.74, 43.72, 10.0),
    2: (33.38, 1.85, 32.42, 7.87, 14.17),
    3: (138.9, 2.63, 45.12, 8.07, 1.28),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-2.3663064, 3.7617092e-06, -2.7766876e-07, -6.8586438e-09, 1.553613e-10, 3.7829969e-12, 7.5169781e-14, 6.9304268e-16, -2.6492972e-17, -1.6506476e-18, -4.8674379e-20, -7.9449044e-22, 2.6575477e-23, 2.2563584e-24, 6.1446541e-26, -4.0918665e-28, -1.7250485e-28, 3.4274273e-30, -9.5240375e-33),
    7: (-0.4494816, 1.2736705e-05, -1.2671016e-07, -3.4706183e-09, -1.3542558e-10, -5.5179026e-12, -7.1264055e-14, -2.2536623e-15, -5.9214144e-17, -1.2552772e-18, -2.434315e-20, -2.6263612e-22, 6.6078256e-24, 7.496841e-25, 4.3655771e-26, 2.1802818e-27, 9.9201698e-29, 4.0605448e-30, -1.8027295e-31),
    8: (-0.5014067, 1.3382205e-05, -2.4334792e-07, -7.2927792e-09, -3.0729075e-10, -4.0083228e-12, -6.8317457e-14, -5.3642835e-16, 2.5094028e-17, 1.5645198e-18, 6.0706596e-20, 1.9196184e-21, 5.5853771e-23, 1.6249674e-24, 5.6403987e-26, -2.3061948e-27, -6.571969e-29, -9.8596355e-31, 4.2134425e-32),
}  # fmt: skip


def rows(d8, d17, d20):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-141.9228, 1.778, (1.755199, 27.5)),  # 1
        (219.9475, 10.671, None),
        (309.8431, 10.815, (1.433871, 95.2)),
        (-99.6433, 6.423, None),
        (168.5436, 7.496, (1.496999, 81.5)),  # 5
        (-199.969, 0.12, None),
        (44.8246, 9.699, (1.59522, 67.7)),
        (226.8464, d8, None),
        (45.0656, 0.8, (2.001003, 29.1)),
        (13.2163, 5.542, None),  # 10
        (-65.1412, 0.8, (1.882997, 40.8)),
        (51.674, 1.167, None),
        (189.0046, 5.344, (1.808095, 22.8)),
        (-12.7763, 0.8, (1.834807, 42.7)),
        (1106.0354, 0.12, None),  # 15
        (27.3028, 2.22, (1.620411, 60.3)),
        (73.3536, d17, None),
        (-27.1314, 0.81, (1.772499, 49.6)),
        (96.3255, 2.02, (1.95906, 17.5)),
        (-305.7395, d20, None),  # 20
        (0.0, 1.59, None),  # 21: stop
        (-286.9926, 3.795, (1.834807, 42.7)),
        (-34.0079, 2.35, None),
        (69.3024, 6.58, (1.51633, 64.1)),
        (-26.5704, 0.8, (1.882997, 40.8)),  # 25
        (-109.6605, 30.155, None),
        (1985.2014, 4.909, (1.517417, 52.4)),
        (-32.9537, 0.12, None),
        (51.2705, 5.415, (1.59522, 67.7)),
        (-36.1663, 0.814, (1.834807, 42.7)),  # 30
        (29.8376, 1.558, None),
        (46.4607, 8.753, (1.59522, 67.7)),
        (-16.3624, 0.958, (1.882997, 40.8)),
        (-94.5752, 6.323, None),
        (1857.1031, 5.359, (1.696797, 55.5)),  # 35
        (-30.1887, 0.0, None),
        (0.0, 33.0, (1.608589, 46.4)),
        (0.0, 13.2, (1.516329, 64.1)),
        (0.0, 10.393, None),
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
