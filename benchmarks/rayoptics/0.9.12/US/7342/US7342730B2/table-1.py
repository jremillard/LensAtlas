"""Zoom lens, 12 elements, 4.15 to 32.04 mm, f/2.88 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d11, d19, d21, d23
    1: (1.5, 17.828, 1.0, 3.032, 2.338),
    2: (15.161, 5.556, 3.155, 3.803, 6.026),
    3: (30.315, 1.5, 4.439, 14.965, 4.492),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -5.87266e-05, 6.46273e-07, -4.68387e-08, 3.91263e-10),
    13: (-1.0, -3.48648e-05, -3.00931e-06, -3.70329e-08, 1.03273e-09),
    14: (-1.0, -1.43578e-05, -1.31604e-06, -2.29296e-07, 6.84268e-09),
    21: (-1.0, 0.00014701, -1.94538e-06, 8.1058e-08, -6.28292e-09),
}  # fmt: skip


def rows(d3, d11, d19, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (36.909, 1.0, 1.84666),  # 1
        (24.696, 5.49, 1.7725),
        (139.46, d3, None),
        (34.465, 0.9, 1.883),
        (8.558, 3.38, None),  # 5
        (300.0, 1.3, 1.805),
        (7.406, 2.29, None),
        (14.25, 3.21, 1.84666),
        (-17.372, 0.58, None),
        (-12.356, 0.8, 1.883),  # 10
        (-200.0, d11, None),
        (0.0, 0.5, None),
        (9.12, 2.77, 1.5829),
        (-37.935, 0.1, None),
        (8.153, 2.38, 1.497),  # 15
        (23.007, 1.0, 1.84666),
        (5.956, 0.74, None),
        (14.134, 1.94, 1.48749),
        (-34.031, d19, None),
        (40.368, 1.5, 1.515),  # 20
        (53.88, d21, None),
        (10.877, 2.1, 1.48749),
        (30.159, d23, None),
        (0.0, 1.22, 1.5168),
        (0.0, 1.1, None),  # 25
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
