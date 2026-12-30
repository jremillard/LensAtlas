"""Zoom lens, 13 elements, 6.6 to 38.1 mm, f/2.9 to 3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d26
    1: (0.5, 15.092, 4.771, 0.1, 3.959279),
    2: (8.898, 6.694, 2.465, 2.405, 3.966736),
    3: (15.092, 0.5, 0.2, 4.671, 3.948867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.0768e-05, 2.704e-06, -3.2896e-08, 0.0),
    7: (0.0, -2.6886e-06, 2.4656e-06, 2.8044e-07, 0.0),
    14: (0.0, 2.9944e-05, 2.3942e-06, -2.651e-07, 1.0143e-08),
    17: (0.0, -0.00043785, -8.5525e-07, -5.52e-08, 0.0),
    18: (0.0, 0.0004921, 1.273e-05, 6.6578e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (44.384, 0.8, 1.8335),  # 1
        (26.902, 3.548, 1.48749),
        (-87.224, 0.1, None),
        (18.69, 1.903, 1.71785),
        (34.111, d5, None),  # 5
        (53.697, 0.75, 1.7725),
        (7.151, 4.412, None),
        (-9.136, 0.7, 1.48749),
        (14.748, 1.249, 1.8335),
        (166.857, d10, None),  # 10
        (0.0, 0.5, None),
        (16.402, 1.569, 1.7545),
        (-73.572, 1.0, 1.84666),
        (47.167, d14, None),
        (6.93, 3.195, 1.64598),  # 15
        (-49.092, 1.247, None),
        (-259.88, 1.0, 1.84666),
        (8.606, 2.029, None),
        (10.973, 2.385, 1.48757),
        (-15.859, d20, None),  # 20
        (49.436, 0.6, 1.7545),
        (5.976, 0.102, None),
        (6.145, 1.807, 1.57277),
        (28.181, 1.0, None),
        (0.0, 3.4, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
