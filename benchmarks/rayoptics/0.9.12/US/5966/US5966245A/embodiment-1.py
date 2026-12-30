"""Zoom lens, 12 elements, 8.97 to 72 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (1.5, 42.566, 4.703, 0.306, 9.396243),
    2: (24.957, 19.116, 2.891, 2.132, 9.368722),
    3: (42.069, 2.0, 4.795, 0.229, 9.37784),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.128e-05, 4.3217e-08, 2.3724e-10),
    21: (0.0, 2.6769e-05, 3.702e-07, 1.1006e-08),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (77.1073, 1.8, 1.85504),  # 1
        (48.6092, 5.4, 1.62032),
        (-550.6664, 0.1, None),
        (45.257, 3.8, 1.4572),
        (131.6894, d5, None),  # 5
        (529.1017, 1.0, 1.62032),
        (14.4314, 5.3395, None),
        (-22.5219, 1.0, 1.62032),
        (62.628, 0.2, None),
        (33.9831, 2.0, 1.84281),  # 10
        (233.4402, d11, None),
        (0.0, 1.1, None),
        (23.0027, 5.4399, 1.49845),
        (-12.8087, 1.0, 1.65425),
        (-57.397, d15, None),  # 15
        (85.7734, 3.5883, 1.59446),
        (-42.5755, 0.1, None),
        (21.1073, 1.3831, 1.81264),
        (10.1527, 4.0868, 1.6743),
        (-316.4787, d20, None),  # 20
        (9.4073, 1.5087, 1.57366),
        (6.5254, 3.3484, None),
        (0.0, 5.0, 1.51825),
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
