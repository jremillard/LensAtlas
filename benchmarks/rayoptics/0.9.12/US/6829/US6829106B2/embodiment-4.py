"""Zoom lens, 9 elements, 28.5 to 169.98 mm, f/5.5 to 13.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (2.4, 2.77, 11.73, 8.219199),
    2: (4.19, 2.77, 3.14, 47.797993),
    3: (18.43, 0.2, 3.42, 50.316379),
    4: (17.45, 0.2, 1.73, 86.967427),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 6.2834e-05, 2.8181e-07, 6.9519e-10),
    10: (0.0, 9.7406e-05, 1.1065e-06, -8.0836e-10),
    13: (0.0, -1.0939e-05, 2.2442e-06, 5.2504e-09),
    14: (0.0, -8.3039e-05, 1.6e-06, 5.7422e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-29.222, 1.0, 1.84666),  # 1
        (-36.849, 0.1, None),
        (38.017, 3.0, 1.497),
        (-59.475, d4, None),
        (-13.5, 0.8, 1.7725),  # 5
        (12.518, 2.18, 1.80518),
        (52.375, d7, None),
        (12.342, 1.0, 1.84666),
        (8.54, 3.28, 1.48749),
        (-29.218, 0.33, None),  # 10
        (25.206, 2.3, 1.48749),
        (-21.633, d12, None),
        (-82.609, 3.32, 1.58547),
        (-18.245, 2.98, None),
        (-9.186, 1.4, 1.72916),  # 15
        (540.343, d16, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
