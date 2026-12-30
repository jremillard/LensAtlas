"""Camera lens, 6 elements, 4.52 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0033, -0.0053141, 0.03575, -0.10141, 0.16983, -0.15802, 0.06757, 0.0019332, -0.011805, 0.0026811),
    3: (-0.1324, -0.033751, 0.017731, -0.13556, 0.44615, -0.85901, 1.0174, -0.7317, 0.29219, -0.049571),
    4: (99.0, -0.056172, 0.082455, -0.30313, 1.1473, -2.4451, 3.1333, -2.4035, 1.0197, -0.18355),
    5: (1.123, -0.013287, 0.025433, 0.18836, -0.82043, 2.382, -4.2212, 4.4757, -2.6193, 0.66326),
    6: (99.0, -0.024711, -0.20953, 1.2854, -5.3371, 13.286, -20.521, 19.246, -10.054, 2.2518),
    7: (99.0, -0.0099644, -0.26318, 1.1059, -3.1512, 5.5931, -6.3996, 4.5922, -1.8797, 0.33581),
    8: (-99.0, -0.060578, -0.25827, 0.79275, -1.4228, 1.6525, -1.2773, 0.65097, -0.20115, 0.027587),
    9: (-99.0, -0.035338, -0.27598, 0.70382, -1.0275, 0.96144, -0.55043, 0.18247, -0.031635, 0.0021575),
    10: (-57.3277, 0.057623, -0.086378, -0.036228, 0.13345, -0.12872, 0.065985, -0.019138, 0.0029545, -0.00018849),
    11: (-38.1782, 0.095539, -0.11721, 0.06152, -0.019687, 0.0034752, -0.00017947, -4.3103e-05, 7.6903e-06, -3.7238e-07),
    12: (-0.7343, -0.12002, 0.011617, 0.0049595, -0.0017599, 0.00028856, -3.0372e-05, 2.1448e-06, -9.2635e-08, 1.8182e-09),
    13: (-1.0102, -0.16993, 0.075095, -0.030506, 0.0086818, -0.0016089, 0.00018945, -1.3626e-05, 5.4588e-07, -9.3549e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5767, None),  # 1
    (1.608, 0.8165, 1.55),
    (5.1954, 0.1291, None),
    (25.5033, 0.2573, 1.67),
    (7.4632, 0.2554, None),  # 5
    (200.0, 0.3167, 1.55),
    (-34.6368, 0.1381, None),
    (-88.9217, 0.2566, 1.65),
    (2000.0, 0.4795, None),
    (11.7846, 0.6686, 1.67),  # 10
    (22.2771, 0.1652, None),
    (3.4832, 0.7439, 1.64),
    (1.8002, 0.2676, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5611, None),  # 15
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
