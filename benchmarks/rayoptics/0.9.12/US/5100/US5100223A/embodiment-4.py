"""Video lens, 9 elements, 5.968 to 36.103 mm, f/1.45 to 1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 15.894, 8.161, 2.019, 0.6163858),
    2: (10.58, 6.314, 5.942, 4.238, 0.6113184),
    3: (13.914, 2.98, 7.521, 2.658, 0.6009716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-20.73, 7.483e-05, -1.188e-07, 2.112e-08, -3.638e-10),
    15: (2.509, 0.0001085, 5.003e-07, -7.835e-08, 1.158e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (42.958, 0.9, 1.80518),  # 1
        (20.407, 4.8, 1.58913),
        (-62.676, 0.2, None),
        (15.802, 2.2, 1.58913),
        (30.976, d5, None),  # 5
        (28.571, 0.7, 1.58913),
        (6.012, 2.9, None),
        (-8.314, 0.7, 1.66672),
        (7.421, 2.4, 1.80518),
        (118.398, d10, None),  # 10
        (15.271, 2.6, 1.60311),
        (-53.777, d12, None),
        (14.368, 0.7, 1.80518),
        (6.282, 4.9, 1.6779),
        (-23.114, d15, None),  # 15
        (0.0, 8.0, None),
        (0.0, d17, None),  # 17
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
