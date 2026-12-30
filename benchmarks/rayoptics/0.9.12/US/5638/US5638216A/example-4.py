"""Zoom lens, 9 elements, 1 to 9.49 mm, f/2 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20
    1: (0.15, 3.3, 1.28, 0.800136),
    2: (2.08, 1.37, 0.62, 1.460577),
    3: (3.21, 0.24, 1.36, 0.717734),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.46977, -0.0318999, -0.0125593, 0.00194273, -0.00304251),
    18: (9.61538, -0.00175736, -0.0177114, -0.0414094, 0.0202215),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (9.2104, 0.1709, 1.80518),  # 1
        (4.2217, 0.9658, 1.60311),
        (-28.1894, 0.0342, None),
        (3.4149, 0.5641, 1.6968),
        (7.5484, d5, None),  # 5
        (2.9365, 0.1026, 1.7725),
        (1.1496, 0.5897, None),
        (-2.0583, 0.0855, 1.6968),
        (1.6011, 0.188, None),
        (2.0214, 0.2906, 1.84666),  # 10
        (8.3681, d11, None),
        (0.0, 0.2222, None),
        (2.6892, 0.4957, 1.58313),
        (-5.9691, d14, None),
        (2.2183, 0.0855, 1.84666),  # 15
        (1.1137, 0.0308, None),
        (1.2494, 0.547, 1.58313),
        (-3.8767, 0.8034, None),
        (0.0, 0.906, 1.51633),
        (0.0, d20, None),  # 20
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
