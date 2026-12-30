"""Zoom lens for a copying machine, 6 elements, 210.1 to 185.5 mm, f/7.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (0.549, 7.522, 384.4636),
    2: (11.072, 19.843, 236.4855),
    3: (11.0, 20.0, 514.4526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.632e-07, -1.216e-10, 7.421e-17, -2.79e-22),
    13: (0.0, 3.662e-07, -2.303e-10, -8.562e-17, -3.911e-22),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-110.49, 3.6, 1.5407),  # 1
        (-748.67, d2, None),
        (55.95, 5.5, 1.7425),
        (121.21, 0.3, None),
        (55.84, 5.0, 1.713),  # 5
        (97.4, 3.7, None),
        (507.12, 3.0, 1.5927),
        (38.87, 9.6, None),
        (95.5, 5.8, 1.7725),
        (-238.66, 0.0, None),  # 10
        (0.0, d11, None),
        (358.85, 3.5, 1.5174),
        (129.62, d13, None),  # 13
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
