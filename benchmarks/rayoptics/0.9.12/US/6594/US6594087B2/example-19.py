"""Zoom lens, 16 elements, 7.15436 to 50.05002 mm, f/2.0482 to 2.5012. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d14, d19, d24, d31
    1: (1.375, 53.62605, 23.19509, 7.0058, 1.19821, -0.0002741087),
    2: (23.10024, 19.09389, 10.31787, 12.70882, 7.5545, 0.0007942965),
    3: (44.56543, 6.13762, 3.56923, 18.49477, 9.33878, 0.003131536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00014335, 3.6008e-07, -1.5707e-09, 0.0),
    15: (0.0, -8.3514e-06, -6.4776e-10, -1.3217e-11, 0.0),
    24: (0.0, 2.1082e-05, 9.2526e-08, -1.4509e-09, 6.86e-12),
}  # fmt: skip


def rows(d5, d13, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (102.8951, 2.2, 1.84666),  # 1
        (61.5389, 11.0, 1.497),
        (-641.2805, 0.275, None),
        (51.418, 6.1875, 1.6968),
        (146.6226, d5, None),  # 5
        (148.722, 1.901, 1.834),
        (15.196, 8.25, None),
        (-17.1556, 1.65, 1.8061),
        (15.0399, 2.0625, None),
        (58.8129, 3.4375, 1.68893),  # 10
        (-74.315, 0.2062, None),
        (241.0544, 4.8125, 1.68893),
        (-21.383, d13, None),
        (0.0, d14, None),
        (37.4279, 3.4375, 1.497),  # 15
        (-462.8778, 0.2062, None),
        (15.8702, 5.5, 1.59551),
        (79.4628, 1.375, 1.8061),
        (14.4884, d19, None),
        (26.6553, 4.125, 1.834),  # 20
        (147.2888, 0.4125, None),
        (142.7176, 1.375, 1.84666),
        (17.8989, 6.1875, 1.497),
        (-22.9886, d24, None),
        (0.0, 23.375, 1.51633),  # 25
        (0.0, 1.375, None),
        (0.0, 2.2, 1.54771),
        (0.0, 1.375, None),
        (0.0, 1.0313, 1.523),
        (0.0, 3.2468, None),  # 30
        (0.0, d31, None),  # 31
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
