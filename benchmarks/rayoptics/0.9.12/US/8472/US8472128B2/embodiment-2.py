"""Miniature camera lens, 6 elements, 2.91 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0, -0.199945, -0.295575, 0.363156, -1.28342, 0.0184724, -0.00901807),
    3: (-2.59991, -0.179133, -0.234962, 0.116881, 0.0438306, -0.398413, -0.0294656),
    4: (-13.6411, -0.0378717, -0.157064, 0.383114, -0.735579, 0.882208, -0.40686),
    5: (-17.7521, -0.0128666, -0.0569435, 0.13659, -0.365198, 0.381649, -0.133304),
    6: (-11.6862, -0.110278, -0.0355723, 0.253623, -0.315556, 0.122083, 0.0),
    7: (-2.80956, -0.123346, -0.0748931, 0.124393, -0.0931038, 0.0259415, 0.0),
    8: (24.2955, 0.0732737, 0.043914, -0.229923, 0.304355, -0.168486, 0.0362944),
    9: (8.91139, -0.0441321, 0.00601185, 0.0136926, 0.00321945, -0.00336698, 0.0),
    10: (-20.0, -0.0284601, 0.00891708, -0.00997159, -0.000134409, 0.00258371, 0.0),
    11: (-4.29397, -0.0890875, 0.144312, -0.121023, 0.0664974, -0.0169713, 0.00263892),
    12: (-1.0, -0.092484, -0.0352599, 0.0307522, -0.00678038, -0.00156356, 0.000736725),
    13: (-4.48402, -0.0902062, 0.0333096, -0.0109395, 0.00223692, -0.000272734, 1.29863e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.073, None),  # 1
    (-28.5714, 0.546, 1.544),
    (-1.18412, 0.126, None),
    (-23.6688, 0.265, 1.65),
    (2.15425, 0.164, None),  # 5
    (1.9929, 0.329, 1.544),
    (2.19669, 0.17, None),
    (-6.1989, 0.489, 1.544),
    (-4.8031, 0.186, None),
    (-5.6577, 0.626, 1.544),  # 10
    (-0.67035, 0.1, None),
    (4.3311, 0.346, 1.53),
    (0.56704, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.291, None),  # 15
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
