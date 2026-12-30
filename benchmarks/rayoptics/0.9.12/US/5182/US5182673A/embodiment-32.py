"""Zoom lens, 9 elements, 36 to 101.998 mm, f/2.79 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (27.867, 7.135926),
    2: (10.886, 16.75485),
    3: (0.8, 32.93897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.72687, -4.71044e-06, -1.87939e-08, -3.43989e-10, -3.30003e-13),
    15: (-0.735749, -1.89956e-05, 1.99939e-08, -7.55682e-10, 3.13668e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-75.718, 0.8, 1.883),  # 1
        (31.613, 0.854, None),
        (33.068, 4.443, 1.78472),
        (814.262, d4, None),
        (20.278, 6.324, 1.53256),  # 5
        (-39.688, 3.415, 1.788),
        (-61.881, 1.0, None),
        (0.0, 1.0, None),
        (24.36, 4.096, 1.55671),
        (-27.498, 1.0, 1.84666),  # 10
        (53.547, 16.539, None),
        (124.097, 7.596, 1.7552),
        (-12.399, 1.0, 1.883),
        (-96.981, 5.853, None),
        (-12.455, 1.2, 1.6516),  # 15
        (-37.922, d16, None),  # 16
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
