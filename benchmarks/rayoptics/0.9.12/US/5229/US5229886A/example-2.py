"""Zoom lens, 12 elements, 28.95 to 76.8 mm, f/4.5 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d23
    1: (1.46, 19.72, 1.8, 20.0, 39.96384),
    2: (13.21, 10.15, 11.38, 10.42, 39.64255),
    3: (38.47, 2.26, 19.26, 2.54, 39.4684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 3.269e-06, -1.442e-09, 1.123e-10, -5.009e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (76.09, 1.8, 1.7725),  # 1
        (25.76, 6.81, None),
        (-456.58, 1.6, 1.7725),
        (46.73, 0.1, None),
        (34.26, 3.9, 1.80518),  # 5
        (81.9, d6, None),
        (61.74, 1.5, 1.80518),
        (24.3, 0.12, None),
        (25.04, 4.0, 1.6968),
        (-119.88, 0.1, None),  # 10
        (37.25, 3.15, 1.6968),
        (-239.59, d12, None),
        (0.0, 1.75, None),
        (-53.76, 2.1, 1.80518),
        (-27.21, 1.3, 1.60311),  # 15
        (41.94, d16, None),
        (133.79, 1.3, 1.80518),
        (37.73, 0.42, None),
        (48.38, 4.5, 1.58313),
        (-37.0, d20, None),  # 20
        (138.52, 5.2, 1.65844),
        (-30.71, 1.3, 1.56732),
        (107.87, d23, None),  # 23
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
