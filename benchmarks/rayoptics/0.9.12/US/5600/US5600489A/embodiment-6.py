"""Zoom lens for a copying machine, 5 elements, 210.1 to 185.5 mm, f/7.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (1.878, 1.461, 400.3621),
    2: (26.079, 15.255, 252.4003),
    3: (13.99, 32.0, 505.2715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.071e-07, -5.104e-11, 1.937e-14, 1.149e-17),
    3: (0.0, -1.704e-07, -1.056e-10, -4.616e-16, -3.649e-17),
    11: (0.0, 2.023e-08, -1.063e-10, 5.614e-14, 1.09e-17),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-126.0, 3.8, 1.5168),  # 1
        (-326.97, d2, None),
        (44.55, 8.3, 1.6968),
        (94.8, 6.3, None),
        (-299.62, 3.7, 1.5927),  # 5
        (43.04, 5.0, None),
        (0.0, 0.5, None),
        (81.18, 4.9, 1.7725),
        (-135.02, d9, None),
        (179.97, 3.6, 1.5168),  # 10
        (105.37, d11, None),  # 11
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
