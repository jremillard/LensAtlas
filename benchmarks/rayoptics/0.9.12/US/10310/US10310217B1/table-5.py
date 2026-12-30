"""Miniature camera lens, 6 elements, 4.441 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27418, 0.0042636, 0.006772, -0.030356, -0.00018863, 0.006836, 0.018902, -0.025459),
    2: (133.75, -0.1164, 0.12025, -0.045094, -0.052315, 0.008429, 0.018529, -0.010427),
    3: (54.165, -0.13919, 0.1952, -0.064922, -0.038705, -0.0013518, 0.015528, -2.2453e-06),
    4: (4.8548, -0.057478, 0.10032, -0.030572, 0.0059229, -0.027945, 0.05232, -0.026839),
    5: (0.0, -0.10771, -0.0193, -0.009798, -0.021564, 0.050173, 0.0050884, -0.0068709),
    6: (-5.2129, -0.087043, -0.033346, 0.010391, 0.01822, -0.011374, 0.0046389, 0.0018545),
    7: (-105.6, -0.10945, 0.07621, -0.012376, -0.0015576, 0.0013808, -0.0014252, 0.0003071),
    8: (-155.16, -0.1117, 0.060512, -0.0022359, -0.0023313, -0.00031169, 0.00012938, 3.0102e-06),
    9: (-4.9235, -0.064735, 0.0045561, 9.9341e-05, -0.00097216, 0.00059232, -0.0001891, 2.2679e-05),
    10: (0.0, 0.023797, -0.029803, 0.0091113, -0.0015548, 0.00017146, -1.5435e-05, 7.6461e-07),
    11: (-1.8283, 0.020605, -0.015846, 0.0058114, -0.00099051, 8.9637e-05, -4.2268e-06, 8.3193e-08),
    12: (-5.0043, 0.0071192, -0.0080453, 0.0026527, -0.00051372, 5.2487e-05, -2.6785e-06, 5.8482e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.683, 0.57, 1.5439),  # 1
    (15.284, 0.061, None),
    (8.652, 0.317, 1.6448),
    (3.021, 0.43, None),
    (-26.125, 0.316, 1.713),  # 5
    (-6.746, 0.319, None),
    (-5.576, 0.453, 1.6355),
    (-15.503, 0.365, None),
    (2.828, 0.688, 1.5352),
    (-12.493, 0.628, None),  # 10
    (-1.363, 0.264, 1.741),
    (-5.997, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.139, None),  # 14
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
