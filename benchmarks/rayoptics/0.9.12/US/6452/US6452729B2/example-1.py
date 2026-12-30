"""Zoom lens for a digital camera, 8 elements, 4.45 to 12.7 mm, f/2.58 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (12.312, 1.233, 2.066, 1.1987),
    2: (5.0, 5.941, 1.344, 1.197),
    3: (1.0, 11.857, 0.7, 1.1935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00064512, -2.7859e-05, 4.5026e-07),
    4: (0.0, 8.035e-05, -3.5506e-05, 3.3543e-07),
    15: (0.0, 0.0015384, 3.312e-05, 8.4739e-07),
    16: (0.0, -0.00055664, -1.9026e-05, 1.6174e-06),
    17: (0.0, 0.00015165, -2.3729e-05, 1.3818e-06),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (19.698, 0.8, 1.54072),  # 1
        (5.198, 3.187, None),
        (-29.535, 0.8, 1.522),
        (8.903, 1.149, None),
        (13.334, 1.5, 1.84666),  # 5
        (97.326, d6, None),
        (0.0, 0.6, None),
        (9.366, 1.705, 1.7545),
        (40.867, 0.1, None),
        (6.624, 2.251, 1.7545),  # 10
        (39.738, 0.448, None),
        (-1936.446, 0.8, 1.84666),
        (4.801, 0.783, None),
        (5.654, 2.567, 1.522),
        (76.172, d15, None),  # 15
        (-50.0, 3.0, 1.7545),
        (-10.441, d17, None),
        (0.0, 2.0, 1.5168),
        (0.0, d19, None),  # 19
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
