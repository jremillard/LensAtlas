"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (7.36, 12.45, 16.12, 1.95, 31.779),
    2: (18.19, 4.11, 9.19, 6.39, 33.068),
    3: (25.2, 0.92, 0.8, 10.96, 32.814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.8668e-05, -1.5618e-07, 2.4809e-10, 2.7642e-15, -4.8267e-16, 4.5637e-19, -1.5639e-22),
    4: (0.0, 8.1152e-05, -7.1789e-08, -1.2676e-10, 6.7859e-13, 7.8175e-16, -5.5994e-18, 4.4762e-21),
    26: (0.0, -1.0294e-05, 2.3078e-08, 2.5604e-10, 6.4445e-12, 0.0, 0.0, 0.0),
    27: (0.0, 1.7947e-05, 1.4301e-07, -7.5248e-10, 1.1398e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (51.418, 2.3, 1.834),  # 1
        (26.303, 3.95, None),
        (-125.028, 4.0, 1.53159),
        (732.97, 3.0, None),
        (32.238, 2.0, 1.84666),  # 5
        (26.356, d6, None),
        (-118.84, 3.87, 1.74077),
        (-45.762, 0.3, None),
        (184.166, 1.5, 1.497),
        (15.966, 6.22, None),  # 10
        (-502.581, 4.97, 1.64769),
        (-23.374, 1.8, 1.7725),
        (104.119, d13, None),
        (92.233, 4.37, 1.72),
        (-54.778, d15, None),  # 15
        (35.578, 3.0, 1.6935),
        (97.371, 1.86, None),
        (28.242, 5.18, 1.497),
        (-44.018, 0.3, None),
        (0.0, d20, None),  # 20
        (-96.119, 1.5, 1.834),
        (13.419, 4.35, 1.48749),
        (-59.541, 2.52, None),
        (-14.189, 1.93, 1.8061),
        (-26.646, 0.3, None),  # 25
        (71.938, 5.33, 1.48749),
        (-16.428, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
