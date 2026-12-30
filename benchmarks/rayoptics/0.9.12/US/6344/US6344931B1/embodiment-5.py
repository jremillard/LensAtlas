"""Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d7, d15, d17
    1: (2.0, 23.51, 4.92, 0.000455),
    2: (10.46, 11.31, 8.65, 0.007335),
    3: (12.38, 1.99, 16.05, 0.009158),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.497e-05, -1.022e-07, 0.0),
    14: (0.0, -0.0001051, 1.053e-05, -5.34e-08),
    15: (0.0, 8.322e-05, 1.213e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (47.333, 3.88, 1.48749),  # 1
        (0.0, d2, None),
        (30.85, 1.2, 1.883),
        (9.204, 6.69, None),
        (-33.783, 1.0, 1.54814),  # 5
        (10.269, 3.82, 1.72825),
        (226.589, d7, None),
        (0.0, 1.0, None),
        (15.33, 2.34, 1.6516),
        (-91.099, 0.1, None),  # 10
        (9.391, 3.01, 1.48749),
        (35.534, 1.84, 1.84666),
        (9.347, 1.9, None),
        (48.659, 1.79, 1.58913),
        (-32.597, d15, None),  # 15
        (0.0, 15.0, 1.51633),
        (0.0, d17, None),  # 17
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
