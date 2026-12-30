"""Camera lens, 6 elements, 2.935 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.15201, -0.295618, 3.667546, -17.507979, 49.858368, -86.887113, 90.82713, -52.319427, 12.755691),
    3: (0.0, -0.801904, 4.040848, -15.74523, 45.026184, -89.45631, 120.414215, -104.561342, 52.766692, -11.743754),
    4: (-8.710805, -0.588696, 4.035398, -15.912294, 42.808926, -78.742584, 96.550925, -75.206307, 33.568708, -6.576702),
    5: (-60.741292, -0.434831, 0.62049, -0.216093, -2.200851, 7.013876, -11.024323, 9.850996, -4.75282, 0.960809),
    6: (-7.983587, -0.212419, -1.230995, 7.0393, -18.586252, 30.752132, -33.05157, 22.299761, -8.534529, 1.40941),
    7: (-6.745827, -0.032776, -0.190268, 0.880698, -0.600135, -2.17356, 5.808451, -6.308927, 3.358196, -0.712967),
    8: (225.406284, -0.03804, -0.126573, 0.259696, -0.396589, 0.472446, -0.203912, 0.0, 0.0, 0.0),
    9: (92.656417, -0.073569, -0.176189, 0.993979, -3.54489, 7.449524, -9.461351, 7.249042, -3.049947, 0.536233),
    11: (-6.049507, -0.378117, 1.037453, -2.328884, 3.872309, -4.199768, 2.902997, -1.241756, 0.300667, -0.0316),
    12: (0.401606, -0.30981, 0.091516, 0.138452, -0.219011, 0.148161, -0.055931, 0.012165, -0.00143, 7e-05),
    13: (-3.831134, -0.205935, 0.169506, -0.097757, 0.037479, -0.009586, 0.00159, -0.000161, 9e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.08, None),  # 1
    (0.0, 0.25, 1.65038),
    (36.518, 0.025, None),
    (1.88, 0.72947, 1.5441),
    (-2.1552, 0.02, None),  # 5
    (3.215, 0.18, 1.65038),
    (1.2091, 0.40019, None),
    (-100.0, 0.28973, 1.65038),
    (-24.6181, 0.15931, None),
    (-3.5715, 0.545, 1.5348),  # 10
    (-0.979, 0.24997, None),
    (3.0434, 0.39012, 1.5441),
    (0.8054, 0.3262, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.49999, None),  # 15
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
