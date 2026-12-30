"""Miniature camera lens, 7 elements, 4.26 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.787, 0.031388, -0.010679, 0.0234, -0.037089, 0.031034, -0.015058, 0.0036829, -0.00033825, 0.0),
    2: (-21.8882, 0.049337, -0.025941, -0.004497, -0.016425, 0.01808, -0.0035192, -0.0012271, 0.00039276, 0.0),
    3: (-6.0432, -0.059765, 0.085087, -0.12368, 0.089709, -0.03852, 0.015635, -0.0053762, 0.00082316, 0.0),
    4: (-4.0054, -0.069651, 0.11705, -0.16785, 0.15375, -0.081819, 0.026027, -0.0024107, -0.00082058, 0.0),
    5: (0.4152, -0.054845, 0.035266, -0.04277, 0.0098134, 0.036391, -0.05223, 0.033206, -0.0081611, 0.0),
    6: (3.0846, -0.020034, -0.0011883, -0.031817, 0.072854, -0.11287, 0.099119, -0.043271, 0.0071373, 0.0),
    8: (-99.0, -0.11247, 0.19841, -0.92364, 2.4616, -4.1383, 4.4124, -2.8643, 1.0337, -0.15991),
    9: (-86.3621, -0.12551, 0.17982, -0.43102, 0.57986, -0.49239, 0.27901, -0.090528, 0.011732, 0.00018923),
    10: (-21.6923, -0.1094, 0.15924, -0.069997, -0.22676, 0.39617, -0.3187, 0.15369, -0.043462, 0.0054658),
    11: (-32.1794, -0.12907, -0.034821, 0.39734, -0.64031, 0.52073, -0.24417, 0.066699, -0.0098834, 0.00061543),
    12: (-3.2011, 0.033712, -0.40827, 0.55766, -0.46758, 0.24486, -0.078855, 0.014993, -0.0014926, 5.5203e-05),
    13: (5.0, 0.21558, -0.46712, 0.46557, -0.30827, 0.13722, -0.039958, 0.007246, -0.00073882, 3.2265e-05),
    14: (-73.6319, -0.21986, 0.088808, -0.014961, 0.00095882, -5.1095e-07, 6.8755e-06, -1.6097e-06, 6.2634e-08, 1.6781e-09),
    15: (-11.2413, -0.12308, 0.058634, -0.021248, 0.0058532, -0.0011754, 0.00015441, -1.1767e-05, 4.3756e-07, -5.0487e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9357, 0.6514, 1.55),  # 1
    (4.1661, 0.086, None),
    (2.9037, 0.25, 1.67),
    (1.7838, 0.1513, None),
    (2.2911, 0.5964, 1.55),  # 5
    (30.011, 0.0068, None),
    (0.0, 0.4421, None),
    (99.9217, 0.2817, 1.67),
    (14.2946, 0.1805, None),
    (11.6584, 0.302, 1.65),  # 10
    (14.1702, 0.1755, None),
    (3.5259, 0.3836, 1.55),
    (58.6395, 0.311, None),
    (42.5598, 0.4, 1.54),
    (1.7868, 0.2025, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.55, None),  # 17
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
