"""Zoom lens, 11 elements, 28.974 to 135.273 mm, f/4.777 to 7.238. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22
    1: (0.941, 20.678, 7.247, 38.979),
    2: (16.799, 9.584, 3.371, 57.084),
    3: (34.904, 1.136, 0.981, 69.031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -4.8739e-07, -4.2944e-09, 2.9606e-10, 4.1414e-14),
    22: (0.0, 2.5331e-05, 1.03e-07, -6.3982e-10, 3.3047e-12),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (171.235, 2.7, 1.80518),  # 1
        (65.318, 7.0, 1.48749),
        (-233.902, 0.25, None),
        (47.467, 5.0, 1.741),
        (126.603, d5, None),  # 5
        (147.095, 1.75, 1.7725),
        (15.149, 5.44, None),
        (-30.189, 1.7, 1.72916),
        (34.694, 0.2, None),
        (28.963, 3.25, 1.84666),  # 10
        (-144.835, d11, None),
        (0.0, 1.0, None),
        (30.63, 2.8, 1.48749),
        (-88.234, 0.25, None),
        (28.578, 2.8, 1.48749),  # 15
        (-368.468, 1.0, None),
        (-38.957, 1.54, 1.84666),
        (735.609, d18, None),
        (41.204, 5.6, 1.56384),
        (-39.891, 9.871, None),  # 20
        (-29.119, 1.7, 1.79952),
        (-55.173, d22, None),  # 22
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
