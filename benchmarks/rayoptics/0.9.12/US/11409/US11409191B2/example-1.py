"""Projection lens, 30 elements, 7.968 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 48
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (5.0114, 3.0828e-06, -1.099e-09, 4.9092e-13, -3.2583e-17, 0.0),
    34: (0.0, 1.8733e-05, -2.9859e-08, 4.1452e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (109.698, 7.9, 1.70154),  # 1
    (61.03, 14.299, None),
    (91.565, 5.7, 1.834),
    (44.599, 13.666, None),
    (196.663, 9.0, 1.83404),  # 5
    (36.73, 17.558, None),
    (1838.837, 2.9, 1.834),
    (47.583, 19.622, None),
    (-32.401, 3.072, 1.84666),
    (-156.892, 9.242, None),  # 10
    (-62.372, 9.315, 1.91082),
    (-48.824, 0.906, None),
    (-288.294, 14.391, 1.90366),
    (-66.401, 0.3, None),
    (152.79, 8.276, 1.834),  # 15
    (-6537.371, 89.355, None),
    (233.605, 1.8, 1.60342),
    (38.868, 3.335, None),
    (52.111, 8.118, 1.437),
    (-69.839, 0.3, None),  # 20
    (51.737, 7.188, 1.437),
    (-243.261, 6.569, None),
    (82.783, 2.25, 1.8061),
    (32.396, 6.004, None),
    (52.239, 13.497, 1.437),  # 25
    (-34.244, 0.857, None),
    (-43.807, 2.362, 1.8061),
    (-122.04, 0.42, None),
    (51.567, 13.234, 1.437),
    (-40.913, 1.11, None),  # 30
    (-47.554, 2.4, 1.62004),
    (32.482, 10.738, None),
    (192.809, 8.668, 1.80835),
    (-43.925, 3.0, None),
    (100.842, 6.287, 1.85478),  # 35
    (-439.033, 3.0, None),
    (55.708, 5.892, 1.80518),
    (140.133, 7.705, None),
    (0.0, 20.956, None),
    (-33.974, 4.45, 1.5168),  # 40
    (-26.46, 2.522, None),
    (-25.345, 1.919, 1.8061),
    (183.258, 8.834, None),
    (-42.566, 7.117, 1.91082),
    (-28.781, 11.957, None),  # 45
    (-3609.037, 10.223, 1.58913),
    (-43.329, 53.745, None),
    (0.0, 13.131, None),
    (-3412.862, 5.486, 1.437),
    (-43.675, 10.473, None),  # 50
    (-30.545, 1.8, 1.8061),
    (88.741, 1.476, None),
    (53.111, 9.372, 1.437),
    (-37.425, 0.3, None),
    (105.046, 6.841, 1.59282),  # 55
    (-63.988, 11.962, None),
    (-27.909, 2.209, 1.8061),
    (222.994, 3.083, None),
    (2089.083, 13.626, 1.55032),
    (-34.707, 0.631, None),  # 60
    (-1793.687, 8.102, 1.80518),
    (-69.645, 16.055, None),
    (0.0, 85.0, 1.5168),
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),  # 65
    (0.0, 1.5, None),  # 66
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
