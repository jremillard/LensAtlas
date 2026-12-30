"""Zoom lens, 7 elements, 3.05 to 7.9 mm, f/1.02 to 1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d7, d15, d17
    1: (10.103, 7.7, 1.0, 4.227183),
    2: (2.587, 4.387, 4.313, 4.2284),
    3: (1.62, 0.651, 8.049, 4.228552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.595589e-05, -1.817728e-08, 1.016315e-08, 4.301033e-12),
    10: (1.3710183, -0.0003744645, 5.078833e-06, -4.936176e-07, 5.136866e-09),
    11: (-123.0703588, -3.960936e-05, 7.247353e-06, -4.811472e-07, 5.67636e-09),
}  # fmt: skip


def rows(d6, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.753, 0.87, 1.83932),  # 1
        (5.946, 4.12, None),
        (-15.309, 0.9, 1.74678),
        (15.308, 0.91, None),
        (15.702, 3.01, 1.85504),  # 5
        (0.0, d6, None),
        (0.0, d7, None),
        (11.999, 4.85, 1.73234),
        (0.0, 0.43, None),
        (12.332, 2.6, 1.57486),  # 10
        (-32.74, 0.15, None),
        (-40.208, 0.81, 1.85504),
        (9.401, 0.54, None),
        (13.259, 3.96, 1.71615),
        (-13.259, d15, None),  # 15
        (0.0, 5.0, 1.51825),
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
