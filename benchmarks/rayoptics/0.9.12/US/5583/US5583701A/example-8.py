"""Zoom lens, 16 elements, 35.855 to 83.95 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22, d28, d32
    1: (1.656, 11.361, 10.59, 0.75, 39.719091),
    2: (8.999, 6.326, 5.37, 15.396, 39.710659),
    3: (17.215, 0.868, 1.668, 28.392, 39.700634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -6.1061e-06, -2.0895e-08, 1.2709e-10, -4.1619e-13),
}  # fmt: skip


def rows(d5, d15, d22, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (125.0406, 1.2265, 1.80518),  # 1
        (59.0212, 7.0158, 1.713),
        (-257.6238, 0.11, None),
        (30.1869, 3.6292, 1.497),
        (46.192, d5, None),  # 5
        (62.1117, 1.6175, 1.81554),
        (19.0951, 3.6053, None),
        (74.6325, 0.9916, 1.741),
        (28.6808, 0.6949, None),
        (27.4443, 2.322, 1.84666),  # 10
        (61.6827, 3.3669, None),
        (-26.952, 0.9622, 1.691),
        (151.8739, 0.6509, None),
        (57.0254, 1.5672, 1.84666),
        (200.4309, d15, None),  # 15
        (0.0, 0.5714, None),
        (84.8622, 2.2256, 1.835),
        (-70.3361, 0.0713, None),
        (69.1753, 2.2973, 1.835),
        (-86.2306, 0.8876, None),  # 20
        (-34.7427, 1.2, 1.7552),
        (230.506, d22, None),
        (50.8005, 3.5048, 1.835),
        (-48.2129, 0.8647, None),
        (0.0, 0.9788, 1.80518),  # 25
        (30.8993, 2.6091, None),
        (-175.3266, 1.3348, 1.741),
        (-94.4305, d28, None),
        (105.8868, 3.6774, 1.741),
        (-83.7517, 1.8553, None),  # 30
        (-38.8672, 1.0643, 1.80518),
        (-51.4329, d32, None),  # 32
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
