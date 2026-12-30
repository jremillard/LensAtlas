"""Zoom lens, 11 elements, 38 to 114 mm, f/3.55 to 10.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20
    1: (10.985, 2.427879),
    2: (4.193, 25.477979),
    3: (0.271, 65.398862),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.1276e-06, 3.0103e-08, -4.32715e-10),
    13: (0.0, 3.05607e-06, 1.30471e-07, -1.6649e-09),
}  # fmt: skip


def rows(d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.992, 3.52, 1.80518),  # 1
        (87.504, 2.1, None),
        (-23.323, 1.19, 1.7725),
        (-497.747, 3.86, None),
        (25.048, 2.4, 1.58913),  # 5
        (-38.01, 0.3, None),
        (-28.35, 0.9, 1.834),
        (30.563, 0.3, None),
        (49.772, 2.4, 1.58913),
        (-22.947, 0.2, None),  # 10
        (46.953, 0.9, 1.8061),
        (19.24, 2.4, 1.6968),
        (-37.052, d13, None),
        (-120.953, 3.4, 1.5927),
        (-24.496, 2.4, None),  # 15
        (-29.363, 1.1, 1.7725),
        (86.534, 6.0, None),
        (-15.34, 1.5, 1.8042),
        (146.645, 4.8, 1.84666),
        (-43.91, d20, None),  # 20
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
