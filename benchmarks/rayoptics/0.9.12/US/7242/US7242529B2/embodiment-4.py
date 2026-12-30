"""Zoom lens, 11 elements, 6.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d12, d15, d22, d28
    1: (0.5, 11.07, 4.66, 4.12, 0.790703),
    2: (5.05, 6.52, 2.86, 5.91, 0.789827),
    3: (9.57, 2.0, 1.87, 6.91, 0.776202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.72705, -6.9361e-05, -1.127e-07, -9.6052e-10, 0.0),
    14: (-0.37643, -5.0352e-05, 4.982e-08, -2.7115e-08, 0.0),
    22: (6.3105, 0.0015612, 2.0632e-05, 2.5957e-06, -2.6209e-07),
    23: (-5.0, -0.00029351, -2.8128e-05, 5.7462e-07, 0.0),
    24: (-5.0, -0.0015212, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (72.272, 0.7, 1.84666),  # 1
        (9.756, 2.08, None),
        (0.0, 4.8, 2.0033),
        (0.0, 4.8, 2.0033),
        (0.0, 0.25, None),  # 5
        (18.711, 2.2, 1.72),
        (-16.235, d7, None),
        (49.004, 0.55, 1.51633),
        (14.294, 0.89, None),
        (-15.084, 0.55, 1.7725),  # 10
        (7.718, 1.37, 1.84666),
        (24.681, d12, None),
        (0.0, 0.85, None),
        (9.394, 1.05, 1.7432),
        (16.706, d15, None),  # 15
        (10.243, 2.19, 1.61272),
        (-31.854, 0.2, None),
        (6.872, 2.82, 1.48749),
        (-15.275, 0.55, 1.84666),
        (8.646, 1.74, None),  # 20
        (34.317, 1.2, 1.5247),
        (10.296, d22, None),
        (-27.308, 1.93, 1.5247),
        (-8.473, 0.65, None),
        (0.0, 0.8, 1.51633),  # 25
        (0.0, 0.2, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
print(json.dumps(out))
