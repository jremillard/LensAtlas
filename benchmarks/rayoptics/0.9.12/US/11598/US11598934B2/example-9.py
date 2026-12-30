"""Miniature camera lens, 7 elements, 6.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0522, 0.000649, 0.002222, -0.00461, 0.006172, -0.00499, 0.002486, -0.00075, 0.000126, -9.1e-06),
    3: (3.1462, -0.00593, 0.017211, -0.01961, 0.012657, -0.00426, 0.000252, 0.000337, -0.00011, 1.06e-05),
    4: (3.9169, -0.02501, 0.019994, -0.0232, 0.017497, -0.00876, 0.002887, -0.00058, 6.21e-05, -2.7e-06),
    5: (0.4932, -0.01592, 0.014373, -0.01965, 0.019139, -0.01172, 0.004561, -0.00107, 0.000136, -7.1e-06),
    6: (-0.5649, 0.008253, 0.000968, 0.004997, -0.00885, 0.00926, -0.00587, 0.002276, -0.00049, 4.6e-05),
    7: (35.2385, -0.00023, 0.002979, -0.00067, -0.0056, 0.012064, -0.01127, 0.005664, -0.00149, 0.000162),
    8: (-99.0, -0.02986, 0.019746, -0.04749, 0.066908, -0.06353, 0.038834, -0.0147, 0.003125, -0.00029),
    9: (-99.0, -0.03623, 0.023247, -0.02891, 0.025007, -0.01543, 0.006349, -0.00164, 0.000241, -1.5e-05),
    10: (-2.4536, -0.04879, 0.018791, -0.00814, 0.003156, -0.00124, 0.000376, -7.6e-05, 8.82e-06, -4.3e-07),
    11: (-16.2593, -0.04049, 0.012189, -0.00296, 0.000481, -5.7e-05, 3.28e-06, 2.67e-07, -5.4e-08, 2.31e-09),
    12: (-16.9189, -0.00024, -0.00302, 0.000972, -0.00023, 3.31e-05, -2.7e-06, 1.24e-07, -3e-09, 3.08e-11),
    13: (-14.3182, 0.013107, -0.0056, 0.001516, -0.00029, 3.61e-05, -2.7e-06, 1.25e-07, -3.1e-09, 3.3e-11),
    14: (-0.891, -0.01957, 0.004255, -0.0003, 1.79e-06, 1.08e-06, -8.1e-08, 2.79e-09, -4.9e-11, 3.58e-13),
    15: (-15.1259, -0.01692, 0.003512, -0.00052, 5.38e-05, -3.8e-06, 1.73e-07, -5e-09, 8.05e-11, -5.6e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7277, None),  # 1
    (2.4836, 0.8282, 1.55),
    (6.3207, 0.035, None),
    (4.5107, 0.31, 1.67),
    (2.9293, 0.2006, None),  # 5
    (4.8623, 0.4559, 1.55),
    (11.468, 0.6228, None),
    (-37.0114, 0.43, 1.67),
    (76.9231, 0.4342, None),
    (7.135, 0.47, 1.65),  # 10
    (7.0761, 0.7415, None),
    (6.9782, 1.0882, 1.55),
    (-6.2515, 0.6171, None),
    (-4.8896, 0.64, 1.54),
    (3.9855, 0.304, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5125, None),  # 17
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
