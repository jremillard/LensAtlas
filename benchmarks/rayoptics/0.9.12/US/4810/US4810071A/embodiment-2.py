"""Zoom lens, 6 elements, 10 to 25 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d6, d13
    1: (1.6, 25.147, 8.768317),
    2: (26.355, 0.4, 8.760406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0017969, -6.8465e-05, 2.3162e-06),
}  # fmt: skip


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (26.2661, 1.5, 1.80518),  # 1
        (19.9259, 0.24, None),
        (20.6741, 5.2, 1.49216),
        (376.1796, d4, None),
        (-50.5185, 1.4, 1.49216),  # 5
        (17.3739, d6, None),
        (7.3148, 3.0, 1.7725),
        (-45.2515, 0.8, None),
        (0.0, 1.1, None),
        (-13.5104, 1.0, 1.80518),  # 10
        (12.6077, 0.88, None),
        (-7.4657, 1.6, 1.7725),
        (-4.6254, d13, None),  # 13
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
print(json.dumps(out))
