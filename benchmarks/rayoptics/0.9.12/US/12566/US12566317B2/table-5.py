"""Wide-angle lens, 6 elements, 3.77 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.088676, 0.0039644, -0.079707, 0.27444, -0.35543, -0.17185, 1.1701, -1.3456, 0.51691),
    2: (0.0, -0.1349, 0.023389, -0.0082445, -0.063499, 1.1094, -3.3707, 4.8565, -3.4721, 0.9915),
    3: (29.0242, -0.07349, -0.012847, -0.00022935, 0.20685, -0.40856, 0.38929, -0.1818, 0.027313, 0.0051685),
    4: (0.0, 0.0070982, -0.088363, 0.011298, 0.14711, -0.22715, 0.10789, 0.052042, -0.075728, 0.025475),
    5: (-1.6237, -0.11953, 0.12207, -0.46224, 0.98963, -1.331, 1.1466, -0.60888, 0.1822, -0.023608),
    6: (0.0, -0.16435, 0.21369, -0.44652, 0.66617, -0.6693, 0.442, -0.18169, 0.041091, -0.0033654),
    7: (92.0382, -0.13147, -0.02152, 0.23341, -0.45892, 0.53806, -0.39408, 0.17678, -0.043868, 0.0045262),
    8: (0.0, -0.079413, -0.21628, 0.79449, -1.6221, 2.1023, -1.5782, 0.21121, 0.98638, -1.2695),
    9: (0.0, 0.1582, -0.43109, 0.79345, -0.91416, 0.53293, 0.13627, -0.594, 0.61228, -0.37777),
    10: (-1.0, -0.036501, 0.05698, 0.058383, -0.37612, 0.85162, -1.1841, 1.106, -0.71643, 0.32547),
    11: (-1.0, -0.24543, 0.12406, 0.030558, -0.12188, 0.1135, -0.062593, 0.023351, -0.0061611, 0.0011662),
    12: (-1.0, -0.36978, 0.27748, -0.16959, 0.077475, -0.026163, 0.0065573, -0.0012253, 0.00017079, -1.7644e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.425, 0.2739, 1.62),  # 1
    (10.3044, 0.0904, None),
    (8.5597, 0.664, 1.55),
    (-2.4814, 0.03, None),
    (3.5228, 0.2222, 1.67),  # 5
    (1.9657, 0.4598, None),
    (22.5623, 0.2877, 1.62),
    (6.6873, 0.4063, None),
    (-3.6979, 0.8636, 1.55),
    (-1.348, 0.03, None),  # 10
    (1.8712, 0.8238, 1.54),
    (0.9559, 0.7502, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6782, None),  # 14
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
