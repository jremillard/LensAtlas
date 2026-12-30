"""Zoom lens, 11 elements, 6.46 to 31.001 mm, f/3.64 to 4.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d15, d20, d21, d25
    1: (1.0, 18.86, 8.44, 6.8, 10.49, 1.91),
    2: (10.93, 8.94, 4.11, 11.13, 9.6, 2.8),
    3: (18.86, 1.0, 2.07, 13.07, 11.4, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.748, 5.4285e-05, 1.60485e-07, 5.72772e-10, 1.54234e-11),
    8: (-0.769, -0.000173713, 1.43381e-06, -6.28482e-08, 1.23906e-09),
    16: (-10.741, -0.000236898, -2.98324e-06, -1.16695e-07, 0.0),
    17: (0.0, -8.67559e-05, -1.50524e-06, -9.02808e-08, 8.16542e-10),
}  # fmt: skip


def rows(d6, d12, d15, d20, d21, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (9484.771, 1.0, 1.84666),  # 1
        (21.472, 1.8, None),
        (0.0, 10.4, 1.834),
        (0.0, 0.1, None),
        (41.426, 3.18, 1.7432),  # 5
        (-18.992, d6, None),
        (-18.723, 1.0, 1.8061),
        (9.372, 1.91, None),
        (-20.685, 1.07, 1.8061),
        (635.707, 0.1, None),  # 10
        (39.589, 2.06, 1.84666),
        (-21.78, d12, None),
        (0.0, 1.01, None),
        (28.468, 2.52, 1.8061),
        (118.663, d15, None),  # 15
        (28.871, 5.0, 1.48749),
        (-11.414, 0.1, None),
        (1849.026, 1.48, 1.72916),
        (-33.641, 1.1, 1.80518),
        (35.506, d20, None),  # 20
        (0.0, d21, None),
        (14.028, 0.8, 1.84666),
        (6.567, 0.16, None),
        (6.982, 2.9, 1.72916),
        (93.363, d25, None),  # 25
        (0.0, 0.76, 1.54771),
        (0.0, 0.55, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 29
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
