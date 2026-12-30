"""Zoom lens, 13 elements, 3.583 to 102.011 mm, f/1.45 to 3.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d14, d20, d23
    1: (0.65, 28.793, 7.405, 6.068),
    2: (23.494, 5.948, 3.092, 10.381),
    3: (27.521, 1.921, 11.67, 1.803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.31e-05, 3.48e-07, -2.06e-08, 1.93e-10),
    21: (0.0, -0.000134, -1.1e-06, 8.89e-08, -2.21e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (126.358, 1.4, 1.8),  # 1
        (37.513, 7.15, 1.497),
        (-297.156, 0.2, None),
        (39.76, 4.54, 1.497),
        (313.113, 0.15, None),  # 5
        (29.73, 3.45, 1.6968),
        (77.263, d7, None),
        (55.345, 0.8, 1.883),
        (6.329, 3.495, None),
        (-15.344, 0.6, 1.883),  # 10
        (27.08, 0.444, None),
        (16.96, 3.19, 1.84666),
        (-16.96, 0.6, 1.7725),
        (-280.185, d14, None),
        (0.0, 0.35, None),  # 15
        (11.688, 3.66, 1.68997),
        (-408.92, 0.15, None),
        (18.522, 3.78, 1.51633),
        (39.174, 1.04, 1.90366),
        (9.458, d20, None),  # 20
        (11.65, 4.13, 1.61881),
        (-7.762, 0.74, 1.84666),
        (-13.694, d23, None),
        (0.0, 2.41, 1.51633),
        (0.0, 2.672, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
