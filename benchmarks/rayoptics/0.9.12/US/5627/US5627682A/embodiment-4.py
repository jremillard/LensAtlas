"""Zoom lens, 14 elements, 9.1 to 70.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.46  # no value depends on it

POSITIONS = {  # d7, d13, d17, d27
    1: (1.5, 16.7751, 19.3268, 11.94069),
    2: (17.5126, 2.4695, 17.6197, 11.94054),
    3: (26.0196, 10.4032, 1.2, 11.92407),
}

ASPHERES = {  # surface: K, A4, A6, A8
    22: (0.0, -9.5827e-05, -4.2545e-07, 7.7114e-11),
    25: (0.0, -1.4953e-05, -1.9812e-06, -5.4445e-09),
}  # fmt: skip


def rows(d7, d13, d17, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (114.0114, 1.9, 1.8466),  # 1
        (59.6438, 6.0, 1.497),
        (-1072.3002, 0.1, None),
        (53.6706, 5.2, 1.497),
        (1760.6009, 0.1, None),  # 5
        (32.7539, 4.4, 1.497),
        (81.9914, d7, None),
        (81.4003, 1.0, 1.72916),
        (9.7781, 4.5519, None),
        (-38.8252, 1.0, 1.72916),  # 10
        (41.1005, 0.2, None),
        (18.5, 2.9, 1.84666),
        (232.5433, d13, None),
        (-113.8503, 1.0, 1.497),
        (78.5774, 1.1, None),  # 15
        (-37.0605, 1.0, 1.618),
        (-185.2564, d17, None),
        (0.0, 1.0, None),
        (14.2786, 4.0, 1.618),
        (-28.9138, 0.9, 1.71736),  # 20
        (60.0357, 0.2, None),
        (14.9076, 2.4, 1.618),
        (-100.633, 4.594, None),
        (19.3938, 1.3, 1.72047),
        (7.1423, 5.487, None),  # 25
        (12.3482, 1.8, 1.6516),
        (57.8228, d27, None),  # 27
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
