"""Miniature camera lens, 7 elements, 3.677 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.10862, 0.0013632, 0.12858, -0.50186, 1.2654, -1.956, 1.9199, -1.1421, 0.36496, -0.041687),
    2: (-459.91, -0.046786, 0.29806, -0.92062, 2.5147, -4.942, 6.4523, -5.2775, 2.4525, -0.48651),
    3: (-33.626, -0.08996, 0.37567, -1.6259, 5.7382, -13.84, 21.238, -20.187, 10.671, -2.4083),
    4: (1.7401, -0.18079, 0.069637, -0.089733, 0.27784, -0.85574, 1.0994, -0.57665, -0.038534, 0.10863),
    5: (0.0, -0.20836, -0.046879, -0.018073, 0.11062, -0.29259, 0.23534, 0.029132, -0.10801, 0.049107),
    6: (-1.1616, -0.052242, -0.23001, 0.51646, -1.4115, 3.2626, -4.7757, 4.1458, -1.9033, 0.35219),
    7: (-572.4, 0.068219, -0.072389, 0.031051, -0.01519, 0.012839, -0.0038048, 0.0, 0.0, 0.0),
    8: (14.571, -0.20577, 0.041069, -0.0046887, 0.0086484, -0.0042031, 0.00057558, 0.0, 0.0, 0.0),
    9: (0.0, -0.22447, 0.050113, 0.0071921, 0.0055724, -0.0011696, -0.00084714, 0.0, 0.0, 0.0),
    10: (-99.242, -0.18024, 0.089569, -0.072257, 0.086137, -0.057205, 0.019912, -0.0027997, -0.00018421, 6.9098e-05),
    11: (-19.111, 0.13461, -0.32636, 0.41497, -0.35556, 0.18347, -0.05448, 0.0081531, -0.00041161, -1.6654e-06),
    12: (0.0, 0.019155, -0.00076892, -0.015703, 0.0064029, -0.0005707, -0.00023625, 5.76e-05, -1.5824e-06, -3.0671e-07),
    13: (-2.2516, -0.093864, 0.11612, -0.046356, 0.0081729, -0.00061078, 6.302e-05, -1.1118e-05, -1.3024e-06, 3.2891e-07),
    14: (-6.6682, -0.051782, 0.1164, -0.077225, 0.026733, -0.0055931, 0.00069368, -4.3388e-05, 6.3798e-07, 2.7564e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.298, 0.398, 1.713),  # 1
    (7.094, 0.035, None),
    (2.497, 0.254, 1.661),
    (1.98, 0.514, None),
    (-5.834, 0.189, 1.64),  # 5
    (-3.803, 0.022, None),
    (-8.535, 1.084, 1.545),
    (-8.574, 0.025, None),
    (-40.761, 0.231, 1.64),
    (2.674, 0.086, None),  # 10
    (1.444, 0.497, 1.713),
    (66.988, 0.873, None),
    (-0.631426121, 0.245, 1.535),
    (-0.991084097, 0.204, None),
    (0.0, 0.11, 1.713),  # 15
    (0.0, 0.286, None),  # 16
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
out["f"] = focal_length(lens)
print(json.dumps(out))
