"""Zoom lens, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d26
    1: (0.5, 31.38, 1.88, 8.0, 4.430331),
    2: (18.18, 13.7, 5.35, 4.53, 4.454247),
    3: (29.93, 1.95, 1.55, 8.33, 4.507503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-4.797077, 2.349963e-05, -9.871715e-07, 2.685512e-09, -2.003012e-11),
}  # fmt: skip


def rows(d5, d10, d16, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (54.278, 1.0, 1.84666),  # 1
        (29.854, 4.45, 1.62299),
        (-797.426, 0.1, None),
        (30.864, 3.05, 1.62299),
        (104.568, d5, None),  # 5
        (34.965, 0.62, 1.72),
        (8.71, 2.63, None),
        (-11.489, 0.6, 1.72),
        (7.146, 2.54, 1.78471),
        (35.974, d10, None),  # 10
        (0.0, 1.4, None),
        (16.897, 3.75, 1.497),
        (-11.908, 0.85, 1.78471),
        (-19.448, 0.1, None),
        (16.81285, 2.75, 1.58913),  # 15
        (-36.295, d16, None),
        (-46.557, 0.6, 1.62041),
        (12.451, d18, None),
        (29.01, 1.7, 1.6485),
        (-18.719, 0.1, None),  # 20
        (34.902, 0.55, 1.8061),
        (6.715, 0.26, None),
        (7.923, 2.15, 1.5924),
        (-30.544, 1.0, None),
        (0.0, 3.69, 1.51633),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
