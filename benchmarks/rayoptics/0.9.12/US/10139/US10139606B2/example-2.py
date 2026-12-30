"""Projection zoom lens, 16 elements, 13.35 to 16.69 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.67  # no value depends on it

POSITIONS = {  # d11, d13, d15, d16, d19, d22, d27
    1: (51.201, 1.189, 21.825, 7.134, 2.385, 3.121, 4.147),
    2: (28.463, 14.536, 27.726, 3.826, 2.328, 3.401, 10.722),
    3: (13.778, 19.804, 33.171, 1.418, 2.0, 2.82, 18.011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.0247e-06, -3.1354e-09, 2.2093e-12, -8.7327e-16, 1.7776e-19),
    3: (0.0, -6.2656e-06, 4.9589e-09, -3.3117e-12, 2.0471e-15, -6.0933e-19),
}  # fmt: skip


def rows(d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (552.855, 4.2, 1.6516),  # 1
        (60.78, 16.0, None),
        (87.058, 2.6, 1.7725),
        (27.825, 14.82, None),
        (-57.297, 2.0, 1.497),  # 5
        (62.514, 8.49, None),
        (-108.109, 2.0, 1.74399),
        (316.339, 4.51, None),
        (107.418, 2.3, 1.92285),
        (56.675, 13.8, 1.72046),  # 10
        (-53.084, d11, None),
        (124.006, 2.8, 1.48749),
        (188.554, d13, None),
        (51.517, 4.8, 1.69894),
        (734.287, d15, None),  # 15
        (0.0, d16, None),
        (103.011, 3.5, 1.51633),
        (-39.886, 1.3, 1.90365),
        (-165.491, d19, None),
        (-345.517, 1.2, 1.90365),  # 20
        (25.563, 4.9, 1.51633),
        (-32.405, d22, None),
        (-21.451, 1.3, 1.90365),
        (93.198, 4.9, 1.51633),
        (-32.708, 1.58, None),  # 25
        (305.02, 7.0, 1.497),
        (-26.301, d27, None),
        (93.749, 5.0, 1.92285),
        (-175.752, 3.0, None),
        (0.0, 28.0, 1.51633),  # 30
        (0.0, 3.43, None),
        (0.0, 19.5, 1.80518),
        (0.0, 6.08, None),  # 33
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
