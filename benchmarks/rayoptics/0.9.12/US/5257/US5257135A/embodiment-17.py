"""Zoom lens, 7 elements, 28.8 to 82.5 mm, f/4.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (1.0, 27.031, 38.051298),
    2: (8.945, 12.157, 48.626316),
    3: (20.204, 1.5, 62.586237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 4.0994e-08, -1.0122e-08, -9.5172e-12, 0.0, 0.0),
    3: (0.0, -1.8878e-06, -1.3878e-08, 8.3605e-12, 0.0, 0.0),
    4: (0.0, -6.535e-07, 4.0395e-09, 2.1922e-11, 0.0, 0.0),
    5: (0.0, 1.2076e-05, -1.0788e-07, 1.9551e-10, 0.0, 0.0),
    7: (0.0, -4.2889e-05, 1.3451e-07, 9.6534e-10, -7.7077e-12, 0.0),
    8: (0.0, -6.1065e-05, 1.0665e-07, -9.8517e-10, -2.6664e-12, 0.0),
    10: (0.0, -1.0323e-05, 8.0193e-08, -3.0957e-09, 2.4281e-11, 9.5055e-15),
    13: (0.0, 4.1021e-05, -4.1253e-08, -1.5615e-09, 0.0, 0.0),
    14: (0.0, 9.9108e-05, 2.3415e-07, 2.5357e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (76.02, 2.0, 1.77551),  # 1
        (38.391, 1.0, None),
        (27.207, 5.5, 1.6425),
        (129.682, d4, None),
        (133.378, 1.7, 1.7725),  # 5
        (12.949, 5.3, None),
        (27.498, 2.9, 1.70055),
        (61.472, d8, None),
        (0.0, 1.0, None),
        (15.463, 3.8, 1.6228),  # 10
        (-40.0, 1.0, 1.80518),
        (-88.138, 5.3, None),
        (-50.377, 5.2, 1.84666),
        (-1878.322, d14, None),  # 14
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
