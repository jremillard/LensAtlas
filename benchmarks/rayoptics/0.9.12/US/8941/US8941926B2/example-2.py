"""Zoom lens, 13 elements, 4.05 to 46.46 mm, f/1.83 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22
    1: (0.9, 4.6, 28.82, 16.69, 2.72),
    2: (15.9, 2.1, 16.32, 12.12, 6.59),
    3: (30.62, 2.1, 1.6, 4.76, 13.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000503027, 7.45e-06, -2.42e-08, -1.98e-10),
    9: (0.0, -0.00071705, 7.98e-06, -4.22e-08, -7.95e-10),
    14: (0.0, -9.56e-05, 2.38e-08, 0.0, 0.0),
    15: (0.0, 6.97e-05, 0.0, 0.0, 0.0),
    23: (0.0, -0.000535356, 1.49e-05, 9.6e-08, 0.0),
    24: (0.0, -3.19e-05, 1.02e-05, 3.26e-07, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.61, 2.0, 1.84666),  # 1
        (34.286, 9.6, 1.48749),
        (583.367, 0.15, None),
        (33.205, 5.4, 1.72916),
        (99.758, d5, None),  # 5
        (401.887, 1.1, 1.72916),
        (7.296, 4.03, None),
        (53.197, 1.1, 1.53368),
        (19.372, d9, None),
        (-14.495, 0.85, 1.618),  # 10
        (154.322, 2.2, 1.94595),
        (-30.574, d12, None),
        (0.0, 0.7, None),
        (13.039, 3.2, 1.53368),
        (-19.646, 0.15, None),  # 15
        (65.968, 0.7, 1.84666),
        (17.213, d17, None),
        (20.705, 3.4, 1.713),
        (-33.033, 0.15, None),
        (16.182, 3.8, 1.59551),  # 20
        (-16.182, 0.7, 1.80518),
        (15.696, d22, None),
        (-79.083, 1.6, 1.53368),
        (-13.627, 2.7, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.5, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
