"""Miniature camera lens, 7 elements, 4.05 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.7728, -0.044162, 0.057748, -0.24885, 0.49957, -0.64202, 0.52015, -0.25348, 0.067878, -0.0077092),
    3: (-7.6844, 0.031822, -0.12643, -0.38412, 1.5517, -2.3968, 2.0884, -1.0744, 0.30463, -0.036778),
    4: (-1.3461, -0.10092, 0.17283, -0.8274, 2.1835, -3.1118, 2.6894, -1.4212, 0.42429, -0.05497),
    5: (-99.0, -0.13303, 0.31426, -0.3532, -0.16224, 1.1118, -1.5809, 1.1356, -0.42156, 0.063694),
    6: (3.7705, -0.19378, 0.45734, -0.94444, 1.5631, -1.8658, 1.5004, -0.75144, 0.20768, -0.024379),
    7: (-0.7096, -0.05501, 0.049491, 0.18831, -0.81543, 1.769, -2.2744, 1.7307, -0.7078, 0.11902),
    8: (79.4161, -0.10998, 0.5664, -2.8299, 8.3504, -15.6, 18.526, -13.541, 5.5565, -0.97696),
    9: (-99.0, -0.14328, 0.29213, -0.85159, 1.603, -2.2493, 2.1366, -1.2245, 0.36966, -0.04272),
    10: (-99.0, -0.22545, 0.3389, -0.78969, 1.6158, -2.501, 2.4475, -1.3812, 0.40233, -0.045924),
    11: (69.9474, -0.18905, 0.10995, -0.34507, 0.94376, -1.431, 1.2532, -0.63756, 0.17504, -0.020005),
    12: (11.3739, 0.025686, -0.22545, 0.052454, 0.2145, -0.31933, 0.22434, -0.09351, 0.022816, -0.0024758),
    13: (-6.9482, 0.12492, -0.28009, 0.18577, -0.065892, 0.026217, -0.012303, 0.0036861, -0.00055931, 3.3436e-05),
    14: (-1.3657, -0.076268, -0.23763, 0.31601, -0.16853, 0.05094, -0.0094819, 0.0010843, -7.0289e-05, 1.9853e-06),
    15: (-6.5871, -0.21029, 0.14507, -0.074013, 0.029432, -0.0089373, 0.0019103, -0.00026344, 2.0753e-05, -7.0265e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.03, None),  # 1
    (1.9413, 0.3, 1.54),
    (1.5773, 0.0336, None),
    (1.5101, 0.7769, 1.55),
    (64.3381, 0.03, None),  # 5
    (4.8509, 0.3, 1.67),
    (2.5892, 0.3084, None),
    (20.0036, 0.478, 1.55),
    (-27.8152, 0.115, None),
    (-100.0, 0.3, 1.67),  # 10
    (12.4616, 0.191, None),
    (11.2963, 0.5751, 1.55),
    (-1.7377, 0.308, None),
    (-3.1052, 0.3, 1.54),
    (1.7683, 0.6032, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.1618, None),  # 17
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
