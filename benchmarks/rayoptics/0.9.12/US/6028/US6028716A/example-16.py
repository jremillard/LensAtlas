"""Zoom lens, 11 elements, 28.83 to 101.02 mm, f/4 to 8.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d14, d20
    1: (1.54, 11.51, 4.67, 1.06, 10.66, 6.965295),
    2: (1.78, 7.09, 7.19, 2.92, 3.65, 29.257893),
    3: (3.05, 0.8, 8.85, 4.42, 0.79, 61.617838),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.217, -1.416e-05, -1.354e-07, 3.585e-09),
    14: (-2.913, -8.592e-05, 1.831e-07, -2.68e-10),
}  # fmt: skip


def rows(d2, d4, d9, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (62.55, 2.4, 1.84665),  # 1
        (-704.82, d2, None),
        (-79.39, 1.2, 1.77249),
        (27.29, d4, None),
        (14.31, 0.9, 1.84665),  # 5
        (13.95, 3.5, 1.51822),
        (-22.52, 0.9, 1.84665),
        (-40.19, 1.0, None),
        (0.0, d9, None),
        (-17.92, 2.85, 1.80518),  # 10
        (-109.72, d11, None),
        (264.84, 1.1, 1.84665),
        (46.19, 4.5, 1.80439),
        (-15.33, d14, None),
        (-25.1, 2.5, 1.80518),  # 15
        (-17.84, 1.21, None),
        (-17.91, 1.3, 1.69679),
        (-68.84, 2.13, None),
        (-29.26, 1.4, 1.77249),
        (-308.12, d20, None),  # 20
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
