"""Zoom lens, 11 elements, 4.8 to 95 mm, f/1.65 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21
    1: (0.8, 27.17, 9.89, 6.5),
    2: (20.27, 7.7, 4.24, 12.15),
    3: (26.42, 1.55, 14.3, 2.09),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9
    15: (-0.971802, -1.41237e-05, 0.0, 1.68899e-06, 0.0, 1.13104e-08, 0.0, -3.93385e-10),
    16: (-11.3015, -1.30222e-06, 0.0, 4.58682e-06, 0.0, -4.97281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (65.534, 1.6, 1.84666),  # 1
        (27.639, 6.7, 1.6968),
        (0.0, 0.17, None),
        (26.864, 3.4, 1.804),
        (66.684, d5, None),  # 5
        (77.463, 0.7, 1.883),
        (6.76, 1.95, None),
        (20.424, 0.6, 1.7725),
        (12.026, 1.84, None),
        (-22.172, 0.6, 1.7725),  # 10
        (40.052, 0.3, None),
        (16.128, 1.7, 1.94595),
        (217.453, d13, None),
        (0.0, 1.2, None),
        (10.543, 4.5, 1.58313),  # 15
        (-22.615, 0.5, None),
        (26.128, 0.8, 1.80518),
        (10.802, d18, None),
        (18.581, 3.5, 1.51823),
        (-8.372, 0.6, 1.80518),  # 20
        (-14.422, d21, None),
        (0.0, 2.25, 1.51633),
        (0.0, 3.38, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
