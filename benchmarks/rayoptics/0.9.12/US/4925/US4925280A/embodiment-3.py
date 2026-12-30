"""Zoom lens, 8 elements, 9 to 54 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d10, d16
    1: (3.0, 32.981, 4.685, 21.42207),
    2: (19.853, 16.128, 1.431, 24.67602),
    3: (33.785, 2.196, 2.331, 23.77632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0001443, 1.3165e-06, -1.5799e-08, 0.0, 0.0),
    8: (0.0, 2.6998e-05, 5.47e-07, -3.4881e-10, 0.0, 0.0),
    14: (0.0, 0.0, 0.0, -4.6725e-09, -5.8777e-11, 4.1227e-13),
    16: (0.0, 0.0001377, 1e-07, 5.8833e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (54.5471, 2.0, 1.80518),  # 1
        (29.0894, 8.4995, 1.60311),
        (96.5913, 0.1348, None),
        (37.889, 4.8, 1.70154),
        (188.7687, d5, None),  # 5
        (-28.1499, 0.7, 1.883),
        (11.3471, 4.9883, None),
        (-42.3154, 2.0, 1.84666),
        (-19.6032, d9, None),
        (0.0, d10, None),  # 10
        (22.4986, 4.2, 1.7495),
        (-62.8512, 5.3368, None),
        (-16.2141, 0.7, 1.84666),
        (45.5717, 0.5731, None),
        (18.4373, 6.5, 1.60311),  # 15
        (-13.0827, d16, None),  # 16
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
