"""Miniature camera lens, 7 elements, 4.729 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0020771, 0.012553, -0.024473, 0.027264, -0.017197, 0.0057452, -0.00083036, 0.0, 0.0),
    2: (0.0, -0.040384, 0.053136, -0.045664, 0.024139, -0.0052605, -0.0023317, 0.0017551, -0.00032702, 0.0),
    3: (0.0, -0.081407, 0.11455, -0.10248, 0.079227, -0.051069, 0.024295, -0.006696, 0.00079641, 0.0),
    4: (0.0, -0.053015, 0.085104, -0.071095, 0.049847, -0.02406, 0.0064789, 0.0, 0.0, 0.0),
    5: (0.0, -0.030764, -0.13222, 0.3239, -0.51485, 0.52436, -0.33782, 0.12611, -0.02048, 0.0),
    6: (0.0, 0.042167, -0.30397, 0.70121, -1.12, 1.2341, -0.90296, 0.41126, -0.1031, 0.010673),
    7: (0.0, 0.08376, -0.27459, 0.52532, -0.7221, 0.66845, -0.39081, 0.12741, -0.017294, 0.0),
    8: (0.0, -0.043022, 0.026128, -0.058368, 0.044967, -0.017753, 0.0027957, 0.0, 0.0, 0.0),
    9: (0.0, -0.15287, 0.15922, -0.16849, 0.11649, -0.060077, 0.022489, -0.0048946, 0.0004382, 0.0),
    10: (0.0, -0.19246, 0.12897, -0.095806, 0.066293, -0.043306, 0.021067, -0.0060779, 0.00091078, -5.4803e-05),
    11: (0.071852, -0.035486, -0.018704, -0.0087463, 0.035288, -0.035624, 0.017888, -0.005028, 0.00075879, -4.7569e-05),
    12: (0.0, 0.098737, -0.094484, 0.053166, -0.019118, 0.003393, -3.7456e-05, -8.2477e-05, 1.1796e-05, -5.2339e-07),
    13: (0.0, -0.06281, -0.043953, 0.044535, -0.014683, 0.0026179, -0.00027918, 1.7825e-05, -6.2898e-07, 9.4329e-09),
    14: (-0.43758, -0.096538, 0.01289, 0.0044466, -0.0029004, 0.00076154, -0.00011556, 1.04e-05, -5.1223e-07, 1.0597e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.995, 0.829, 1.545),  # 1
    (10.457, 0.113, None),
    (6.698, 0.24, 1.67),
    (3.522, 0.406, None),
    (23.683, 0.24, 1.67),  # 5
    (28.591, 0.088, None),
    (-26.222, 0.535, 1.545),
    (-38.821, 0.175, None),
    (5.049, 0.4, 1.5661),
    (4.159, 0.285, None),  # 10
    (3.038, 0.553, 1.545),
    (-7.862, 0.633, None),
    (-4.013, 0.39, 1.5346),
    (3.136, 0.204, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.469, None),  # 16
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
