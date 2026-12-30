"""Zoom lens, 15 elements, 7.27 to 34.94 mm, f/2.44 to 3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d29
    1: (0.5, 18.61, 1.44, 2.42, 4.14),
    2: (13.75, 7.21, 3.91, 4.01, 7.03),
    3: (25.05, 2.0, 7.22, 14.16, 5.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -7.72827e-05, -1.56396e-06, 1.78948e-08, -3.19839e-10),
    15: (0.0, -4.81139e-06, -1.52549e-06, 3.278e-08, -5.58433e-10),
    16: (0.0, 0.000111137, -1.38855e-06, 2.22164e-08, -3.97402e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d29):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (89.651, 2.3, 1.84666),  # 1
        (52.004, 5.52, 1.48749),
        (472.156, 0.2, None),
        (36.878, 5.25, 1.72916),
        (122.645, d5, None),  # 5
        (48.967, 1.7, 1.7725),
        (10.0, 2.75, None),
        (16.7, 1.5, 1.58313),
        (8.723, 5.23, None),
        (-14.07, 1.0, 1.497),  # 10
        (51.774, 0.2, None),
        (27.208, 2.46, 1.84666),
        (-104.437, d13, None),
        (0.0, 1.05, None),
        (16.704, 3.99, 1.6935),  # 15
        (122.028, 2.0, None),
        (-43.999, 2.06, 1.52249),
        (-16.227, 2.28, None),
        (-114.732, 1.0, 1.84666),
        (15.402, 4.45, 1.497),  # 20
        (-15.402, d21, None),
        (37.349, 2.43, 1.84666),
        (-37.349, 0.45, None),
        (-30.433, 1.2, 1.801),
        (30.433, d25, None),  # 25
        (17.283, 3.15, 1.497),
        (-270.0, 2.5, None),
        (-98.292, 1.21, 1.84666),
        (-672.762, d29, None),
        (0.0, 0.8, 1.51633),  # 30
        (0.0, 0.92, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.99, None),  # 34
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
