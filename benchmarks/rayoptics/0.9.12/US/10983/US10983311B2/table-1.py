"""Miniature camera lens, 7 elements, 4 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1143, -0.01728, 0.01916, -0.1055, 0.21896, -0.2744, 0.21339, -0.0987, 0.024822, -0.00265),
    2: (0.7576, 0.026774, -0.16913, 0.12797, 0.12818, -0.29013, 0.20724, -0.04605, -0.014, 0.005813),
    3: (0.165, 0.054633, -0.07918, -0.27524, 1.2616, -2.3125, 2.5019, -1.652, 0.61904, -0.10213),
    4: (-4.5316, -0.01613, 0.13695, -0.65954, 1.5409, -2.0525, 1.5647, -0.5798, 0.029506, 0.026228),
    5: (-5.0042, -0.10119, 0.25289, -0.78781, 1.6764, -1.9091, 0.88548, 0.31318, -0.51065, 0.1537),
    6: (-0.6376, -0.08501, 0.056948, 0.34744, -1.8437, 5.0339, -8.0133, 7.4998, -3.8147, 0.81219),
    7: (99.0, -0.0377, 0.069207, -0.63985, 2.5317, -6.253, 9.606, -8.9293, 4.6056, -1.0081),
    8: (99.0, -0.08425, -0.09383, 0.45236, -1.0834, 1.4764, -1.4184, 1.0054, -0.44355, 0.085976),
    9: (-97.511, -0.20519, 0.13893, -0.48225, 1.6674, -3.2483, 3.422, -1.9389, 0.5497, -0.0604),
    10: (61.5226, -0.17626, 0.085557, -0.25269, 0.73555, -1.1471, 0.99847, -0.48884, 0.12623, -0.01341),
    11: (-99.0, -0.0283, -0.03172, -0.12196, 0.28939, -0.28679, 0.15453, -0.04646, 0.007323, -0.00047),
    12: (-5.975, -0.03666, -0.01108, -0.04421, 0.073376, -0.03955, 0.010349, -0.00137, 7.56e-05, -4e-07),
    13: (-1.6396, -0.10205, -0.06628, 0.10729, -0.0501, 0.012363, -0.00178, 0.000148, -6.3e-06, 9.26e-08),
    14: (-9.4691, -0.1396, 0.0887, -0.04656, 0.018657, -0.0055, 0.001126, -0.00015, 1.16e-05, -3.9e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9554, 0.4072, 1.55),  # 1
    (2.7806, 0.03, None),
    (2.3492, 0.6184, 1.55),
    (24.1754, 0.0, None),
    (2.9893, 0.22, 1.67),  # 5
    (1.8291, 0.3332, None),
    (55.4451, 0.4169, 1.55),
    (-94.6302, 0.1068, None),
    (14.8996, 0.3, 1.67),
    (12.3492, 0.2846, None),  # 10
    (2039.528, 0.6906, 1.55),
    (-1.2417, 0.2406, None),
    (-3.4911, 0.3, 1.54),
    (1.4465, 0.3192, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.5025, None),  # 16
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
