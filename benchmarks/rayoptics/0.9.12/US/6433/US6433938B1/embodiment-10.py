"""Zoom lens, 12 elements, 28.98 to 145.26 mm, f/4.3 to 7.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 18.887, 9.645, 38.917841),
    2: (15.936, 8.656, 4.176, 58.655908),
    3: (30.326, 0.737, 1.516, 77.300432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -3.1468e-05, -5.8852e-08, -4.4515e-11, -2.0747e-13),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (148.634, 2.7, 1.80518),  # 1
        (54.752, 6.65, 1.48749),
        (-261.516, 0.2, None),
        (40.877, 5.0, 1.65844),
        (141.604, d5, None),  # 5
        (107.49, 1.5, 1.7725),
        (14.845, 4.5, None),
        (-43.168, 1.4, 1.72916),
        (39.431, 0.2, None),
        (27.458, 3.45, 1.84666),  # 10
        (-82.928, 0.9, None),
        (-29.851, 1.45, 1.7725),
        (-126.325, d13, None),
        (0.0, 1.0, None),
        (37.913, 2.8, 1.48749),  # 15
        (-49.81, 0.2, None),
        (27.987, 2.8, 1.48749),
        (-339.01, 1.728, None),
        (-36.89, 1.54, 1.80809),
        (-325.148, d20, None),  # 20
        (36.67, 5.0, 1.51633),
        (-37.908, 6.622, None),
        (-222.149, 1.7, 1.75512),
        (59.83, d24, None),  # 24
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
print(json.dumps(out))
