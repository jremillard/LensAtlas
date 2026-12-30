"""Miniature camera lens, 7 elements, 4.07 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3513, -0.01779, 0.011882, -0.11038, 0.24335, -0.33528, 0.28996, -0.14792, 0.040529, -0.00462),
    3: (0.6141, 0.044905, -0.21153, 0.047788, 0.51329, -0.94315, 0.86671, -0.46098, 0.13388, -0.01656),
    4: (0.9425, 0.076793, -0.16436, -0.14536, 1.0909, -2.0085, 2.102, -1.3393, 0.48137, -0.07496),
    5: (-99.0, -0.00025, -0.02008, -0.04822, 0.20145, -0.24741, 0.081503, 0.094282, -0.0938, 0.02347),
    6: (-4.7672, -0.07893, 0.056362, 0.001228, -0.1087, 0.49908, -0.98891, 1.0069, -0.51998, 0.10683),
    7: (-0.7251, -0.08466, 0.086757, -0.01382, -0.11876, 0.44098, -0.75101, 0.70262, -0.33575, 0.063044),
    8: (99.0, -0.03938, 0.085386, -0.55114, 1.8112, -3.8784, 5.3046, -4.4374, 2.0682, -0.40776),
    9: (99.0, -0.13177, 0.053447, 0.13382, -0.64691, 1.0036, -0.86726, 0.49098, -0.18021, 0.031998),
    10: (44.2883, -0.23257, 0.28367, -0.88332, 2.487, -4.7576, 5.5381, -3.7753, 1.3969, -0.21945),
    11: (79.5526, -0.16764, 0.15283, -0.38833, 0.84793, -1.1891, 1.0127, -0.50723, 0.13745, -0.01552),
    12: (87.179, -0.04202, -0.07534, 0.08763, -0.12352, 0.15215, -0.12496, 0.059976, -0.0148, 0.001444),
    13: (-5.8011, -0.01852, -0.10952, 0.17713, -0.18518, 0.12862, -0.05339, 0.012697, -0.0016, 8.37e-05),
    14: (-1.3506, -0.16177, 0.074627, -0.02963, 0.021359, -0.01002, 0.002585, -0.00038, 2.92e-05, -9.5e-07),
    15: (-10.4128, -0.13621, 0.10209, -0.06207, 0.027222, -0.00832, 0.001701, -0.00022, 1.63e-05, -5.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3575, None),  # 1
    (1.9992, 0.405, 1.55),
    (3.3017, 0.03, None),
    (2.908, 0.6471, 1.55),
    (-2579.53, 0.0037, None),  # 5
    (3.0746, 0.22, 1.67),
    (1.8979, 0.3209, None),
    (103.4682, 0.4491, 1.55),
    (-38.3544, 0.0946, None),
    (13.2466, 0.3213, 1.67),  # 10
    (15.4555, 0.2979, None),
    (-20.4203, 0.6382, 1.55),
    (-1.371, 0.2802, None),
    (-3.5415, 0.3, 1.54),
    (1.5115, 0.292, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.479, None),  # 17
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
