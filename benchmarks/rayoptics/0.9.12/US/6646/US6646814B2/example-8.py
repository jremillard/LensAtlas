"""Zoom lens, 14 elements, 9.16 to 35.3 mm, f/2 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.13, 29.49, 11.25, 7.1, 6.27, 1.245445),
    2: (18.16, 12.46, 7.93, 7.57, 9.13, 1.243378),
    3: (28.36, 2.26, 1.46, 10.25, 12.91, 1.240066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.2245e-05, -1.9046e-08, 2.2769e-10, -1.3373e-12),
    26: (0.0, 6.8898e-06, 6.0919e-09, -1.1582e-10, 4.1014e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (82.273, 2.5, 1.84666),  # 1
        (51.0, 7.51, 1.618),
        (311.967, 0.2, None),
        (48.348, 5.24, 1.6968),
        (127.44, d5, None),  # 5
        (92.984, 1.86, 1.757),
        (12.801, 6.2, None),
        (0.0, 1.44, 1.84666),
        (40.785, 2.6, None),
        (-87.048, 1.3, 1.48749),  # 10
        (18.302, 4.34, 1.80518),
        (0.0, d12, None),
        (0.0, d13, None),
        (41.36, 2.55, 1.84666),
        (110.2, 2.21, None),  # 15
        (20.73, 3.2, 1.6935),
        (-200.434, 0.15, None),
        (30.929, 1.12, 1.80518),
        (15.082, d19, None),
        (-11.234, 1.1, 1.80518),  # 20
        (-30.929, 3.29, 1.618),
        (-13.067, 0.15, None),
        (59.024, 3.33, 1.497),
        (-36.069, 0.15, None),
        (95.008, 2.53, 1.6935),  # 25
        (-74.694, d26, None),
        (0.0, 17.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.6, 1.54771),
        (0.0, 1.0, None),  # 30
        (0.0, 0.75, 1.523),
        (0.0, d32, None),  # 32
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
