"""Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.6, 6.238578),
    2: (3.35, 12.751781),
    3: (0.69, 28.130536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.000135466, -5.33741e-06, 4.15846e-08, -1.40359e-08, 0.0),
    7: (0.0, 0.000225815, 8.39612e-07, 2.01894e-08, -1.00922e-08, 0.0),
    10: (0.0, 0.000184318, -3.55273e-06, 3.60674e-07, -1.01797e-08, 1.11433e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (10.384, 1.2, 1.575006),  # 1
        (15.386, 1.24, None),
        (-14.506, 0.85, 1.84666),
        (-26.273, 0.9, None),
        (0.0, 1.15, None),  # 5
        (-31.831, 1.4, 1.58306),
        (-143.217, 0.3, None),
        (19.615, 2.7, 1.518229),
        (-9.264, d9, None),
        (-29.226, 1.85, 1.58306),  # 10
        (-25.614, 4.45, None),
        (-7.301, 1.1, 1.712995),
        (-28.164, d13, None),  # 13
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
