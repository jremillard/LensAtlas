"""Miniature camera lens, 7 elements, 3.975 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.3305, -0.046355, 0.0013899, 0.012577, -0.00026526, -0.0047743, 0.0015659, 0.0),
    2: (-3.0717, -0.036674, -0.013216, 0.015621, 0.013579, -0.021678, 0.014337, 0.0),
    3: (-3.9372, -0.020755, -0.037241, -0.028718, 0.0028532, 0.033185, -0.019247, 0.0),
    4: (0.0, -0.090281, -0.021677, -0.00087699, 0.001001, 0.0031968, 0.0028975, -0.0079951),
    5: (0.0, -0.010805, 0.010283, 0.0057603, 0.0030766, 0.0048694, -0.0014328, -0.00039468),
    6: (0.0, 0.015203, 0.0050462, -0.0024358, 0.0093527, 0.0032035, 0.0015599, 0.0015415),
    7: (-96.323, -0.11006, -0.018825, -0.021841, 0.011023, 0.0093635, 0.0018178, -0.00014966),
    8: (7.3914, -0.069128, -0.015284, 0.0018756, 0.00021671, 0.00027908, 0.0, 0.0),
    9: (-32.903, 0.006723, 0.015366, -0.0097724, -0.00036642, 0.00074524, 0.0, 0.0),
    10: (-2.9552, -0.0672, 0.018506, -0.0021895, 0.00072599, 0.0, 0.0, 0.0),
    11: (21.072, -0.015994, 0.0020924, 0.00014966, -2.5933e-05, 0.0, 0.0, 0.0),
    12: (-3.2932, -0.0045239, -0.00020999, -2.0695e-05, 6.9612e-06, 0.0, 0.0, 0.0),
    13: (-4.051, -0.0010882, -5.0197e-05, 4.8813e-06, -9.1151e-08, 8.7399e-08, 0.0, 0.0),
    14: (-5.7109, -0.0094948, 0.001989, -0.00021251, 1.0018e-05, 7.8287e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.239, 0.18, 1.6713),  # 1
    (1.535, 0.17, None),
    (2.728, 0.479, 1.5445),
    (23.131, 0.08, None),
    (2.165, 0.304, 1.75),  # 5
    (3.116, 0.618, None),
    (9.028, 0.405, 1.6713),
    (4.151, 0.351, None),
    (-6.455, 1.049, 1.5352),
    (-1.152, 0.02, None),  # 10
    (13.035, 0.15, 1.5352),
    (2.904, 0.1, None),
    (2.744, 0.936, 1.5352),
    (1.395, 1.154, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.138, None),  # 16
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
