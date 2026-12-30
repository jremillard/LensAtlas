"""Miniature camera lens, 6 elements, 4.294 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.44956, 0.0033283, -0.011901, -0.019822, 0.0065981, -0.00013293, 0.010963, -0.016049),
    2: (-5.7602, -0.14646, 0.094509, -0.023102, -0.021667, 0.01363, 0.0028703, -0.014082),
    3: (11.937, -0.16964, 0.17548, -0.053176, -0.012681, 0.015546, 0.0073723, -0.015806),
    4: (4.6833, -0.054199, 0.076146, -0.029606, 0.019019, -0.02626, 0.046596, -0.030714),
    5: (0.0, -0.058253, -0.0011876, -0.018682, -0.021393, 0.028065, -0.022367, 0.012989),
    6: (-4.5332, -0.064719, -0.027113, 0.00048021, 0.0034373, -0.013039, 0.0089408, -0.0021557),
    7: (-57.038, -0.12263, 0.071548, -0.013864, -0.00015711, 0.0024772, -0.0012797, 0.00016181),
    8: (8.8994, -0.12324, 0.060183, -0.00097326, -0.0021144, -0.0003283, 0.00010964, -1.3469e-06),
    9: (-5.9072, -0.058538, 0.002765, -0.00094963, -0.0011497, 0.00057407, -0.00018812, 2.3041e-05),
    10: (0.0, 0.040231, -0.032134, 0.009002, -0.0015464, 0.00017927, -1.5578e-05, 9.1183e-07),
    11: (-1.6315, 0.022614, -0.015564, 0.0058371, -0.00098734, 8.9947e-05, -4.232e-06, 6.9976e-08),
    12: (-38.862, 0.0066116, -0.0082022, 0.0026636, -0.0005107, 5.2753e-05, -2.6645e-06, 5.75e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.864, 0.474, 1.5439),  # 1
    (6.168, 0.084, None),
    (6.134, 0.392, 1.6448),
    (3.097, 0.344, None),
    (10.081, 0.634, 1.5439),  # 5
    (-4.995, 0.274, None),
    (-4.741, 0.362, 1.7174),
    (-12.643, 0.283, None),
    (2.672, 0.566, 1.5352),
    (-15.488, 0.805, None),  # 10
    (-1.347, 0.278, 1.713),
    (-7.872, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
