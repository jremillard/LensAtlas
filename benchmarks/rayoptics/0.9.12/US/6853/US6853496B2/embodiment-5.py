"""Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.8, 20.29, 9.32, 1.63),
    2: (6.11, 14.98, 12.04, 1.31),
    3: (10.78, 10.31, 14.87, 1.4),
    4: (18.22, 2.87, 20.73, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -7.5433e-05, -6.2067e-07, 5.1962e-10),
    10: (0.0, -0.00011966, 3.3551e-07, -2.0473e-10),
    11: (0.0, 0.00010574, 4.9431e-08, 3.3e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.447, 1.0, 1.84666),  # 1
        (23.573, 3.15, 1.72916),
        (-1427.111, d3, None),
        (34.168, 0.8, 1.883),
        (8.472, 3.26, None),  # 5
        (-22.545, 0.8, 1.72916),
        (22.545, 0.39, None),
        (12.988, 2.3, 1.82114),
        (93.473, d9, None),
        (10.08, 2.81, 1.58636),  # 10
        (-22.888, 0.1, None),
        (6.11, 2.01, 1.497),
        (10.452, 1.15, 1.84666),
        (4.661, d14, None),
        (14.238, 2.2, 1.6968),  # 15
        (50.018, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
