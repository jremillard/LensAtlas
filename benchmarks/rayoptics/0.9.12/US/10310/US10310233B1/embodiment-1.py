"""Miniature camera lens, 7 elements, 4.156 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1017, 0.0084043, 0.009083, 0.0072344, 0.0056908, 0.0011111, 0.0026701, 0.00086768),
    2: (-314.3468, -0.028102, 0.04005, -0.010861, -0.0074174, 0.0019368, 0.0027403, 0.00079513),
    3: (-45.779, -0.026334, 0.020871, 0.0094202, -0.016146, 0.001303, 0.0096649, 0.0027616),
    4: (-7.6885, 0.00142, 0.0099194, 0.0064829, 0.0096994, 0.00070544, 0.0020193, 0.0016645),
    5: (9.7298, 0.00017265, -0.055171, -0.014423, 0.020529, 0.0055561, -0.02213, 0.014006),
    6: (15.8643, 0.00087638, -0.031533, 0.0073872, 0.00027438, 1.7684e-05, 0.00077683, 3.0984e-05),
    7: (-250.2649, -0.045727, 0.0096101, 0.0021141, 0.00084243, 0.00029324, 0.00024633, 9.0624e-05),
    8: (-370.0, -0.078929, -0.013269, 0.002895, 0.001349, 5.1211e-05, 7.3865e-05, 3.6943e-05),
    9: (-0.0368, -0.051889, -0.036845, -0.0036105, 0.0070649, 0.002083, 0.00034515, 0.00016766),
    10: (-2.4938, -0.051037, 0.00017026, 0.0013895, 0.00085156, 0.00046423, 2.169e-05, 1.2613e-05),
    11: (-370.0, -0.030742, 0.0063215, 0.00078177, 0.0012907, 0.00013047, 4.6306e-05, 3.7839e-07),
    12: (5.1276, 0.00029102, 0.0064274, 0.00012002, 8.0766e-05, 4.78e-06, 1.4001e-07, 4.0229e-07),
    13: (3.6626, -0.012004, 0.003109, 2.8393e-06, 7.6073e-05, 3.2543e-08, 2.9194e-08, 5.3976e-10),
    14: (-8.6334, -0.031707, 0.0052422, 0.0005924, 4.6538e-05, 6.3498e-07, 4.3561e-09, 7.1529e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.953, 0.584, 1.5441),  # 1
    (6.904, 0.05, None),
    (3.5, 0.308, 1.7127),
    (2.677, 0.483, None),
    (-4.985, 0.212, 1.8069),  # 5
    (-6.386, 0.032, None),
    (10.295, 0.52, 1.5441),
    (-144.252, 0.352, None),
    (-6.045, 0.817, 1.5352),
    (-1.288, 0.03, None),  # 10
    (-44.136, 0.363, 1.5855),
    (11.11, 0.467, None),
    (-6.892, 0.367, 1.5352),
    (1.958, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.245, None),  # 16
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
