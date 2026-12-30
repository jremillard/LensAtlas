"""Miniature camera lens, 6 elements, 4.59 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0034, -0.0046613, 0.031574, -0.092693, 0.16245, -0.16158, 0.080483, -0.0092126, -0.007491, 0.0020411),
    2: (0.0, -0.034566, 0.0214, -0.14821, 0.48888, -0.95007, 1.1248, -0.80038, 0.3142, -0.052251),
    3: (88.537, -0.055682, 0.08451, -0.29224, 1.0961, -2.3828, 3.1181, -2.4276, 1.0386, -0.18748),
    4: (5.1067, -0.015452, 0.040582, 0.11906, -0.54519, 1.629, -2.9662, 3.239, -1.9458, 0.50575),
    5: (10.057, -0.044173, -0.090054, 0.53359, -2.2941, 5.6898, -8.7595, 8.2175, -4.3226, 0.98458),
    6: (-77.5063, -0.060281, 0.060943, -0.14465, 0.024954, 0.36283, -0.80504, 0.81323, -0.4179, 0.090098),
    7: (99.0, -0.099294, -0.062648, 0.21062, -0.22809, -0.0047032, 0.32048, -0.38784, 0.1974, -0.038623),
    8: (99.0, -0.054611, -0.17773, 0.46958, -0.7094, 0.71353, -0.44067, 0.15696, -0.029325, 0.0021942),
    9: (-99.0, 0.085548, -0.12193, -0.010925, 0.13136, -0.14811, 0.085623, -0.027695, 0.004732, -0.00033204),
    10: (99.0, 0.10493, -0.1262, 0.06874, -0.024858, 0.0058188, -0.00077594, 3.919e-05, 2.0423e-06, -2.262e-07),
    11: (-0.7541, -0.13171, 0.019733, 0.0029705, -0.001534, 0.00026767, -2.6616e-05, 1.5908e-06, -5.2663e-08, 7.2246e-10),
    12: (-1.0094, -0.16627, 0.078757, -0.034375, 0.010635, -0.0021603, 0.00027905, -2.196e-05, 9.5808e-07, -1.7761e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5979, 0.8129, 1.55),  # 1
    (5.0658, 0.1278, None),
    (19.3315, 0.25, 1.67),
    (6.3815, 0.2288, None),
    (11.251, 0.2883, 1.55),  # 5
    (10.924, 0.1697, None),
    (27.4219, 0.284, 1.65),
    (500.0, 0.4977, None),
    (-269.4782, 0.6197, 1.67),
    (2294.41, 0.0648, None),  # 10
    (3.1127, 0.8463, 1.64),
    (1.8864, 0.4538, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.449, None),  # 14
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
