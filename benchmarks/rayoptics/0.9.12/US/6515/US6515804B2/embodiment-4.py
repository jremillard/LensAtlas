"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.51 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.84927, 3.0, 0.5, 1.66844),
    2: (4.77463, 8.12568, 0.5, 1.728795),
    3: (2.0, 13.33737, 0.5, 1.734023),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00026055, 2.4879e-05, -1.7356e-06, 3.7237e-08),
    8: (0.0, -0.00048239, -1.3488e-07, 3.7095e-07, -3.4605e-08),
    13: (0.0, -0.000747, 1.3414e-06, -9.1025e-09, -1.7156e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (18.4649, 1.0, 1.801),  # 1
        (5.7101, 2.4859, None),
        (300.0, 0.9, 1.6935),
        (10.0496, 0.2, None),
        (8.3439, 1.8232, 1.80518),  # 5
        (33.8392, d6, None),
        (0.0, 1.0, None),
        (14.7277, 2.8383, 1.58913),
        (-10.934, 0.3, None),
        (4.2185, 2.3364, 1.6968),  # 10
        (9.1355, 0.5, 1.84666),
        (2.9663, d12, None),
        (-24270.0, 1.7314, 1.58913),
        (-7.225, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.0, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
