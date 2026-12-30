"""Miniature camera lens, 6 elements, 4.276 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.81688, 0.017935, 0.013283, -0.00286, -0.0003, 0.004457, -0.00104),
    3: (5.263002, -0.04665, 0.030028, 0.036002, -0.09565, 0.094791, -0.0367),
    4: (-22.9882, -0.13254, 0.157434, -0.06024, -0.04892, 0.081115, -0.03988),
    5: (-10.5294, -0.05257, 0.129335, -0.08867, 0.064475, -0.03896, 0.015469),
    6: (6.324669, -0.05627, -0.06234, 0.033089, 0.048355, -0.1326, 0.072517),
    7: (-90.0001, -0.0632, -0.08129, 0.014747, 0.012894, -0.01101, 0.003732),
    8: (3.608043, 0.039541, -0.16214, 0.135774, -0.05518, 0.021801, -0.00487),
    9: (0.0, -0.03738, -0.0605, 0.060356, -0.01733, -0.00052, 0.000928),
    10: (-1.0241, -0.056, 0.000435, 0.000586, 0.000761, -0.00165, 0.000467),
    11: (-0.72238, 0.069092, -0.02638, 0.018292, -0.00531, 0.000701, -3.9e-05),
    12: (0.0, -0.02191, 0.013075, -0.001, -4.7e-05, 6.47e-06, 1.55e-07),
    13: (-15.1597, -0.03625, 0.008696, -0.00177, 0.000216, -1.6e-05, 5.53e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.33212, None),  # 1
    (1.905528, 0.540911, 1.666),
    (6.0167, 0.136277, None),
    (7.152222, 0.24, 1.64),
    (3.150216, 0.362078, None),  # 5
    (30.0, 0.621125, 1.535),
    (-5.740368, 0.176538, None),
    (-3.074355, 0.27359, 1.64),
    (-5.785661, 0.280502, None),
    (-35.50186, 0.583695, 1.535),  # 10
    (-1.514786, 0.484362, None),
    (-2.877702, 0.542479, 1.535),
    (2.522926, 0.213869, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.680262, None),  # 15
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
