"""Zoom lens, 7 elements, 5.4 to 15.6 mm, f/2.57 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (22.572, 2.74, 2.280285),
    2: (11.179, 5.844, 2.272476),
    3: (1.713, 13.277, 2.255302),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000434, -5.5461e-06, 2.7915e-08),
    2: (0.0, 0.00026861, 2.504e-06, 2.3353e-07),
    10: (0.0, -0.00030306, -1.3415e-05, -1.9911e-06),
    11: (0.0, 0.0019342, 5.9893e-05, -4.2081e-06),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-34.564, 1.6, 1.5251),  # 1
        (7.185, 3.5, None),
        (10.666, 2.344, 1.75),
        (17.516, d4, None),
        (0.0, 1.5, None),  # 5
        (8.0, 2.941, 1.8042),
        (-8.598, 0.01, 1.514),
        (-8.598, 0.6, 1.70055),
        (8.182, 0.2, None),
        (5.244, 3.249, 1.5251),  # 10
        (6.0, d11, None),
        (21.195, 2.0, 1.48749),
        (-16.672, 1.086, None),
        (0.0, 3.4, 1.5168),
        (0.0, d15, None),  # 15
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
