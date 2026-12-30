"""Zoom lens, 8 elements, 8.5 to 32.5 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18
    1: (2.0, 28.07, 8.72, 0.013081),
    2: (11.37, 12.29, 15.13, 0.01972),
    3: (5.67, 1.7, 31.43, 0.019287),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0001048, -5.448e-07, -3.194e-09),
    15: (0.0, 5.578e-05, 1.303e-06, 5.122e-08),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (58.024, 3.34, 1.48749),  # 1
        (0.0, d2, None),
        (21.621, 1.2, 1.804),
        (8.642, 4.6, None),
        (-37.411, 1.2, 1.7865),  # 5
        (26.915, 1.51, None),
        (19.048, 2.35, 1.84666),
        (77.188, d8, None),
        (0.0, 1.0, None),
        (12.432, 2.71, 1.48749),  # 10
        (-57.067, 0.12, None),
        (11.653, 3.42, 1.48749),
        (16.341, 1.0, 1.84666),
        (8.204, 1.13, None),
        (47.025, 2.09, 1.58913),  # 15
        (-20.415, d16, None),
        (0.0, 15.0, 1.51633),
        (0.0, d18, None),  # 18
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
