"""Zoom lens, 11 elements, 4.8 to 94.39 mm, f/1.65 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21
    1: (0.72, 28.36, 9.6, 7.1),
    2: (20.81, 8.27, 4.43, 12.26),
    3: (27.15, 1.92, 14.69, 2.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9
    15: (-0.860027, 2.12921e-06, 0.0, 2.72892e-06, 0.0, 4.5789e-09, 0.0, -5.94387e-10),
    16: (-21.5573, 1.46828e-05, 0.0, 6.62351e-06, 0.0, -8.38539e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (63.263, 1.6, 1.84666),  # 1
        (27.111, 6.29, 1.6968),
        (1525.195, 0.17, None),
        (26.708, 3.23, 1.804),
        (64.501, d5, None),  # 5
        (56.421, 0.2, 1.883),
        (6.623, 1.93, None),
        (17.756, 0.2, 1.7725),
        (10.773, 1.91, None),
        (-24.802, 0.2, 1.804),  # 10
        (51.245, 0.49, None),
        (15.233, 1.73, 1.94595),
        (107.928, d13, None),
        (0.0, 1.3, None),
        (11.183, 4.2, 1.58313),  # 15
        (-32.677, 0.5, None),
        (16.253, 0.8, 1.84666),
        (9.646, d18, None),
        (19.178, 3.25, 1.51633),
        (-9.105, 0.6, 1.84666),  # 20
        (-14.556, d21, None),
        (0.0, 2.25, 1.51633),
        (0.0, 3.79, None),  # 23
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
