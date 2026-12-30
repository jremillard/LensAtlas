"""Miniature camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0282, -0.0016636, -0.0056089, 0.012758, -0.02164, 0.021361, -0.01309, 0.0048074, -0.00098453, 8.5961e-05),
    2: (0.0, 0.01208, 0.0077237, -0.017925, 0.020092, -0.013374, 0.0047882, -0.00079726, 3.0299e-05, 3.963e-06),
    3: (-2.353, -0.014738, 0.032687, -0.0088563, -0.017961, 0.037117, -0.033011, 0.015691, -0.0038483, 0.00038563),
    4: (0.6484, -0.028966, 0.05699, -0.066561, 0.14416, -0.22052, 0.21831, -0.12986, 0.041862, -0.0055869),
    5: (-6.4147, -0.0040084, -0.022234, 0.20968, -0.54275, 0.88924, -0.91126, 0.57152, -0.20056, 0.030327),
    6: (6.4031, -0.049861, 0.041761, -0.085208, 0.20986, -0.35966, 0.39541, -0.26622, 0.10019, -0.01627),
    7: (15.9462, -0.19863, -0.096725, 0.49802, -1.4017, 2.2966, -2.3437, 1.4516, -0.50285, 0.076285),
    8: (-12.2675, -0.15434, 0.020925, 0.095885, -0.29226, 0.44676, -0.40202, 0.21578, -0.063256, 0.007894),
    9: (-16.6191, -0.2942, 0.20856, -0.25676, 0.26528, -0.20031, 0.10568, -0.037136, 0.007561, -0.00064248),
    10: (-1.3538, -0.35788, 0.4119, -0.39487, 0.20126, 0.059038, -0.19675, 0.17384, -0.091255, 0.031936),
    11: (0.0, -0.10189, 0.087892, 0.13005, -0.42507, 0.54842, -0.43856, 0.24007, -0.093212, 0.025941),
    12: (0.0, -0.17579, 0.20494, -0.25235, 0.29635, -0.27001, 0.17586, -0.081138, 0.026678, -0.0062612),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8728, 0.9153, 1.55),  # 1
    (46.4133, 0.1, None),
    (6.5034, 0.2634, 1.68),
    (2.8551, 0.6164, None),
    (4.1649, 0.4096, 1.54),  # 5
    (5.8053, 0.4661, None),
    (6.6605, 0.2255, 1.67),
    (4.1585, 0.7868, None),
    (4.5426, 0.3326, 1.54),
    (1.6598, 0.2607, None),  # 10
    (-305.8856, 0.9275, 1.68),
    (-29.1219, 0.1363, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2297, None),  # 14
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
