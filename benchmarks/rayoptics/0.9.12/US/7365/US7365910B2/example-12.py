"""Zoom lens, 8 elements, 5.02898 to 14.52092 mm, f/2.6544 to 4.5079. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (14.6186, 3.75585, 3.16733),
    2: (7.39251, 8.20107, 5.96897),
    3: (1.8, 4.39975, 15.38987),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00032165, -9.1756e-07, 4.1788e-09),
    8: (0.0, -0.00012083, 1.1516e-07, -2.9381e-08),
    16: (0.0, 0.0013137, -2.0878e-05, 4.9397e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-14.2761, 5.1, 1.50913),  # 1
        (0.0, 5.7941, 1.50913),
        (0.0, 2.1, None),
        (-6.4892, 0.8, 1.64),
        (-84.1654, 1.1935, 1.84666),  # 5
        (-16.8306, d6, None),
        (0.0, 0.4, None),
        (34.9225, 1.4006, 1.7433),
        (-15.2934, 0.15, None),
        (6.121, 3.3481, 1.618),  # 10
        (27.4556, 0.8, 1.84666),
        (4.9467, d12, None),
        (13.638, 1.4415, 1.51633),
        (-143.7586, d14, None),
        (-19.5436, 1.3641, 1.58913),  # 15
        (-7.1346, 0.8, None),
        (0.0, 1.05, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.9669, None),  # 20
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
