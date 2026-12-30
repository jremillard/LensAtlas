"""Zoom lens, 11 elements, 5.33 to 53.24 mm, f/3.33 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d18, d20, d22, d24
    1: (0.7, 18.878, 2.279, 6.978, 1.733, 1.189513),
    2: (14.442, 6.223, 7.995, 4.342, 4.369, 1.192771),
    3: (25.764, 0.866, 16.242, 5.424, 3.289, 1.188237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -0.00020145827, -5.0685862e-05, -3.9252682e-06, -5.2465031e-08),
    18: (0.0, 0.00073453181, -4.1199495e-05, -5.3825216e-06, 4.442361e-09),
    20: (0.0, -3.5187027e-05, 9.2366712e-06, -1.025373e-06, 4.2962884e-08),
    22: (0.0, 0.00021467362, -4.9782625e-07, 9.8034716e-08, -4.9476757e-09),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (28.512, 0.9, 1.84666),  # 1
        (19.079, 0.33, None),
        (19.677, 3.61, 1.72916),
        (273.735, d4, None),
        (22.255, 0.7, 1.883),  # 5
        (5.836, 3.99, None),
        (-17.56, 0.7, 1.497),
        (13.717, 0.1, None),
        (10.137, 1.56, 1.92286),
        (20.31, d10, None),  # 10
        (0.0, 0.8, None),
        (6.673, 1.44, 1.72825),
        (17.025, 0.59, None),
        (15.853, 0.7, 1.80518),
        (4.376, 1.95, 1.62041),  # 15
        (-80.486, 0.1, None),
        (7.085, 1.0, 1.53048),
        (7.049, d18, None),
        (128.215, 1.0, 1.607),
        (14.995, d20, None),  # 20
        (8.031, 2.01, 1.53048),
        (38.093, d22, None),
        (0.0, 1.5, 1.5168),
        (0.0, d24, None),  # 24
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
