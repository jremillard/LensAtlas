"""Zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19
    1: (0.55, 22.28, 5.63, 6.67),
    2: (10.66, 12.16, 3.06, 9.24),
    3: (20.78, 2.05, 9.44, 2.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.549204, -5.53825e-06, -2.35506e-07, 9.95678e-09),
    14: (-37.7037, 0.000203627, -2.32415e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (43.894, 1.2, 1.84666),  # 1
        (23.0, 4.66, 1.60311),
        (-280.034, 0.2, None),
        (20.274, 2.7, 1.6968),
        (51.12, d5, None),  # 5
        (28.122, 0.8, 1.883),
        (6.54, 2.26, None),
        (-18.942, 0.6, 1.804),
        (7.022, 0.86, None),
        (8.972, 1.52, 1.92286),  # 10
        (36.078, d11, None),
        (0.0, 1.56, None),
        (6.952, 3.01, 1.58313),
        (-42.383, 0.15, None),
        (10.978, 0.7, 1.8466),  # 15
        (6.327, d16, None),
        (12.88, 2.95, 1.48749),
        (-5.663, 0.6, 1.8061),
        (-9.592, d19, None),
        (0.0, 2.0, 1.51633),  # 20
        (0.0, 1.0, None),  # 21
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
