"""Zoom lens for a small image sensor, 6 elements, 4.6 to 7.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d9, d13
    1: (6.84, 2.35, 0.9268146),
    2: (3.256, 5.933, 0.7724837),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000675, 2.21e-06, 0.0),
    3: (0.0, -0.000364, 2.664e-05, -1.07e-06),
    4: (0.0, 0.000364, -2.664e-05, 1.07e-06),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (40.6504, 1.4, 1.62),  # 1
        (3.393, d2, None),
        (9.8707, 1.597, 1.8),
        (-9.8707, 2.347, None),
        (0.0, 0.458, None),  # 5
        (43.282, 0.93, 1.78),
        (3.804, 0.098, None),
        (4.665, 2.68, 1.51),
        (-4.665, d9, None),
        (0.0, 3.02, 1.54),  # 10
        (0.0, 0.729, None),
        (0.0, 0.762, 1.53),
        (0.0, d13, None),  # 13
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
print(json.dumps(out))
