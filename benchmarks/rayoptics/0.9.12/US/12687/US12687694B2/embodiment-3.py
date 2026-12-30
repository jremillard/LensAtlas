"""Miniature camera lens, 7 elements, 5.433 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1032, 0.016627, 0.011738, -0.01934, 0.024516, -0.016537, 0.0058719, -0.00086752, 0.0, 0.0),
    2: (-69.979, 0.06243, -0.10387, 0.1687, -0.22978, 0.22426, -0.14548, 0.058783, -0.013338, 0.0012942),
    3: (10.0, -0.019042, 0.019461, -0.0050445, 0.010027, -0.01156, 0.0053471, -0.00082429, 0.0, 0.0),
    4: (22.0, -0.0064762, 0.020684, 0.012442, 0.0030609, -0.038029, 0.047265, -0.024316, 0.0049569, 0.0),
    5: (-9.1207, -0.05292, 0.020835, -0.037477, 0.044901, -0.033651, 0.013738, -0.0022155, 0.0, 0.0),
    6: (-78.079, -0.053534, 0.029055, -0.047634, 0.048402, -0.029644, 0.01076, -0.0016151, 0.0, 0.0),
    7: (-10.0, -0.065624, 0.055574, -0.15452, 0.2457, -0.24031, 0.14386, -0.049885, 0.0091598, -0.00069001),
    8: (-10.0, -0.069103, 0.038829, -0.046152, 0.030762, -0.011296, 0.0015529, 0.00048043, -0.00020456, 2.056e-05),
    9: (-16.302, -0.10128, 0.10938, -0.10894, 0.078832, -0.040335, 0.013492, -0.0027858, 0.00032067, -1.5614e-05),
    10: (-10.0, -0.17459, 0.13431, -0.094411, 0.05171, -0.020022, 0.0049819, -0.00074057, 5.9498e-05, -1.9843e-06),
    11: (-1.0779, -0.047135, -0.0046662, -0.001654, 0.0016047, -0.00037261, 4.3525e-05, -2.8518e-06, 1.0058e-07, -1.4961e-09),
    12: (21.813, 0.061556, -0.046072, 0.014937, -0.0029223, 0.00036688, -2.9646e-05, 1.4841e-06, -4.1588e-08, 4.9376e-10),
    13: (-3.897, -0.049209, 0.030679, -0.0084023, 0.0013798, -0.00014611, 1.0099e-05, -4.4107e-07, 1.1045e-08, -1.2066e-10),
    14: (-9.2012, -0.052596, 0.024675, -0.0073165, 0.0013187, -0.00015092, 1.1052e-05, -4.9954e-07, 1.2646e-08, -1.3675e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.024, 0.77, 1.5831),  # 1
    (4.884, 0.192, None),
    (30.756, 0.277, 1.67),
    (9.22, 0.337, None),
    (14.272, 0.289, 1.67),  # 5
    (13.906, 0.26, None),
    (-959.459, 0.363, 1.4969),
    (-48.7, 0.518, None),
    (3.944, 0.34, 1.5658),
    (3.335, 0.339, None),  # 10
    (2.553, 0.35, 1.5444),
    (19.178, 0.968, None),
    (-2.327, 0.35, 1.5438),
    (9.916, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.276, None),  # 16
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
