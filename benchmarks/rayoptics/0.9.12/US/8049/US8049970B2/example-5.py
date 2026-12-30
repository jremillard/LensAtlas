"""Zoom lens, 8 elements, 6.6 to 31.69 mm, f/3.83 to 6.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.06, 11.93, 4.68, 3.22),
    2: (7.02, 6.08, 8.08, 3.55),
    3: (11.56, 1.53, 14.2, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000595706, -1.00942e-05, -1.8572e-08, 1.76366e-09),
    6: (-0.296, 0.000125946, 2.71574e-05, -1.58602e-06, -2.36532e-08),
    10: (-0.166, -0.00040947, 8.52393e-05, -5.52668e-06, 1.68277e-06),
    11: (0.0, 0.00112365, 0.000122121, -8.47621e-06, 3.05181e-06),
    15: (-1.49, 5.63156e-05, 1.24063e-05, -7.62267e-07, 1.77234e-08),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.018, 0.8, 1.84666),  # 1
        (12.782, 0.32, None),
        (13.398, 3.0, 1.72916),
        (-63631.002, d4, None),
        (-21.481, 1.0, 1.80495),  # 5
        (4.772, 1.48, None),
        (7.677, 2.16, 1.92286),
        (15.641, d8, None),
        (0.0, 0.1, None),
        (5.096, 2.14, 1.58313),  # 10
        (-14.327, 0.1, None),
        (13.093, 1.41, 1.6968),
        (-13.093, 0.84, 1.68893),
        (4.197, d14, None),
        (11.69, 2.29, 1.52542),  # 15
        (-97.671, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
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
