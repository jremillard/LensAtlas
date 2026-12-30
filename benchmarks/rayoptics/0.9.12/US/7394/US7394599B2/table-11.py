"""Zoom projection lens, 13 elements, 15.92 to 30.86 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d22, d26
    1: (1.04, 26.5, 34.0, 0.5026847),
    2: (5.45, 9.55, 46.54, 0.5114349),
    3: (1.73, 1.08, 58.74, 0.5045025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-33.6336, 4.4169e-05, -8.7891e-08, 3.37096e-10, -2.22272e-13, 1.20284e-16),
    17: (-66.672, 1.62859e-05, 3.28247e-08, -1.41765e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (202.104, 2.5, 1.48749),  # 1
        (-273.494, d2, None),
        (87.044, 2.0, 1.8061),
        (13.244, 7.9, None),
        (-25.697, 1.8, 1.6779),  # 5
        (137.99, 3.66, 1.7552),
        (-29.317, 2.0, None),
        (-13.83, 2.0, 1.8042),
        (-25.027, 0.2, None),
        (500.0, 3.12, 1.7859),  # 10
        (-48.769, d11, None),
        (31.838, 3.37, 1.48749),
        (85.13, 0.43, None),
        (43.359, 4.09, 1.497),
        (-85.268, 11.54, None),  # 15
        (-25.503, 4.16, 1.8061),
        (-106.92, 0.26, None),
        (39.848, 8.1, 1.48749),
        (-23.035, 0.2, None),
        (240.431, 1.2, 1.7995),  # 20
        (19.372, 8.09, 1.48749),
        (-42.767, d22, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),  # 25
        (0.0, d26, None),  # 26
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
