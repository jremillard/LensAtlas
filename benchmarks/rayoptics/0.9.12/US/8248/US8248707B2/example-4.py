"""Zoom lens, 12 elements, 4.79 to 94.49 mm, f/1.65 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23
    1: (0.67, 25.24, 7.51, 6.84),
    2: (20.22, 5.7, 2.66, 11.69),
    3: (24.51, 1.4, 12.94, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.950879, 0.000122186, 1.18292e-06, -1.8537e-09, 3.29077e-10),
    19: (36.2611, -0.000300814, -1.55891e-06, -6.72189e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (56.792, 1.6, 1.84666),  # 1
        (25.828, 7.13, 1.60311),
        (-899.45, 0.2, None),
        (25.404, 3.62, 1.804),
        (75.745, d5, None),  # 5
        (64.274, 0.7, 1.883),
        (6.355, 1.87, None),
        (17.714, 0.6, 1.7725),
        (11.146, 1.7, None),
        (-25.447, 0.6, 1.7725),  # 10
        (30.421, 0.3, None),
        (13.847, 1.66, 1.94595),
        (78.491, d13, None),
        (0.0, 1.3, None),
        (10.133, 3.36, 1.58313),  # 15
        (86.836, 2.44, None),
        (-74.636, 0.65, 1.84666),
        (36.631, 0.58, None),
        (57.105, 1.56, 1.58313),
        (-42.525, d20, None),  # 20
        (17.183, 3.58, 1.51633),
        (-9.574, 0.6, 1.84666),
        (-15.67, d23, None),
        (0.0, 2.25, 1.51633),
        (0.0, 4.02, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
