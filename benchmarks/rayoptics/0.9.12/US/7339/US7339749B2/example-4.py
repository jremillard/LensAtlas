"""Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.65 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (13.63, 5.48, 1.96),
    2: (6.33, 10.41, 1.57),
    3: (2.1, 18.01, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (4.269, -0.000187599, 7.64679e-07, -1.5978e-07, -3.77931e-09, 0.0),
    4: (0.0, -0.000424687, 2.52348e-06, -7.16449e-07, 2.59036e-08, -5.82742e-10),
    6: (2.867, -0.000817109, -2.79925e-05, -1.75116e-06, 0.0, 0.0),
    7: (8.841, 0.000316055, -2.51075e-05, 1.10436e-07, 0.0, 0.0),
    12: (0.0, 0.00059569, -1.46363e-05, 2.97205e-07, 1.48953e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (600.0, 0.9, 1.83481),  # 1
        (6.464, 2.09, None),
        (25.787, 2.29, 1.82114),
        (-72.532, d4, None),
        (0.0, 0.52, None),  # 5
        (9.186, 2.1, 1.58913),
        (-16.117, 0.1, None),
        (4.7, 2.01, 1.60311),
        (7.781, 0.7, 1.84666),
        (3.277, d10, None),  # 10
        (-76.478, 2.3, 1.52542),
        (-8.749, d12, None),
        (0.0, 0.96, 1.54771),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.8, None),  # 16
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
