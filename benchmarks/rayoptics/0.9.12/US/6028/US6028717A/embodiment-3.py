"""Zoom lens, 6 elements, 2.4 to 13.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13, d15
    1: (0.8, 5.758, 3.153, 1.0, 1.65546),
    2: (5.326, 0.9, 3.888, 2.72, 1.658732),
    3: (9.166, 0.9, 1.3, 4.669, 1.667359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.00095052, 0.0068934, -0.0061552, 0.0026096, -0.00033565),
    8: (0.0, -0.0060651, 0.0058394, -0.005196, 0.0019672, -0.00025129),
    12: (0.0, -0.059194, 0.0053292, -0.0082241, 0.0037893, -0.0010144),
    13: (0.0, -0.042408, 0.013116, -0.0082396, 0.0046767, -0.00095123),
}  # fmt: skip


def rows(d4, d8, d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (12.05, 0.55, 1.8335),  # 1
        (8.281, 1.1, None),
        (9.452, 2.003, 1.7725),
        (1013.161, d4, None),
        (50.122, 0.6, 1.7725),  # 5
        (1.865, 1.663, None),
        (-5.658, 0.848, 1.8335),
        (-4.823, d8, None),
        (0.0, d9, None),
        (2.133, 1.578, 1.48749),  # 10
        (-12.714, 0.672, None),
        (59.04, 0.5, 1.8335),
        (5.804, d13, None),
        (0.0, 4.2, 1.5168),
        (0.0, d15, None),  # 15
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
