"""Projection zoom lens, 13 elements, 13 to 19.6 mm, f/2.55 to 3.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.64  # no value depends on it

POSITIONS = {  # d6, d13, d15, d18, d25
    1: (6.9, 18.58, 11.32, 1.41, 32.333),
    2: (11.19, 7.98, 11.09, 2.08, 38.347),
    3: (11.78, 1.58, 9.95, 2.89, 44.652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.7909e-05, -1.5781e-07, 2.5209e-10, -5.053e-14, -4.6002e-16, 8.8615e-19, -6.7085e-22),
    4: (0.0, 7.4653e-05, -8.4976e-08, -1.1802e-10, 7.218e-13, 8.1085e-16, -6.0194e-18, 5.6661e-21),
    24: (0.0, -1.2037e-05, -3.5165e-09, 7.4397e-10, -9.7127e-13, 0.0, 0.0, 0.0),
    25: (0.0, 2.4235e-05, 5.884e-08, -4.3687e-10, 6.1522e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d18, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (48.747, 2.3, 1.834),  # 1
        (26.475, 6.33, None),
        (-56.542, 4.0, 1.53159),
        (-123.318, 3.09, None),
        (55.529, 2.0, 1.84666),  # 5
        (26.86, d6, None),
        (86.821, 5.85, 1.74077),
        (-51.249, 0.3, None),
        (-118.15, 1.5, 1.497),
        (19.644, 7.33, None),  # 10
        (-31.042, 6.0, 1.64769),
        (-18.981, 1.8, 1.7725),
        (-43.602, d13, None),
        (34.287, 4.26, 1.72),
        (-1505.39, d15, None),  # 15
        (17.516, 6.0, 1.497),
        (-177.061, 0.3, None),
        (0.0, d18, None),
        (-123.699, 1.5, 1.834),
        (11.537, 4.6, 1.48749),  # 20
        (-66.81, 2.35, None),
        (-15.505, 1.6, 1.8061),
        (-29.591, 0.3, None),
        (48.37, 4.91, 1.48749),
        (-16.871, d25, None),  # 25
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 27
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
