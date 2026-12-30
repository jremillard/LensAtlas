"""Zoom lens, 13 elements, 9.151 to 17.662 mm, f/4.08 to 5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d10, d23
    1: (5.05, 21.44, 33.392403),
    2: (5.05, 10.6, 40.95968),
    3: (5.05, 2.8, 51.443933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.365e-05, -1.136e-08, 3.949e-12, 1.589e-14, -1.508e-17),
    2: (-1.32, 9.964e-06, 5.843e-08, -7.707e-12, -1.816e-12, 0.0),
    3: (0.0, -5.678e-05, 1.656e-07, 7.063e-10, -3.993e-12, 0.0),
    4: (0.0, 1.859e-05, 2.852e-07, 6.979e-10, 6.88e-12, 0.0),
    22: (-5.09, -2.372e-05, 1.382e-07, 1.285e-09, -8.015e-12, 0.0),
    23: (-0.45, 1.176e-06, 7.896e-10, -9.559e-10, 9.801e-12, 0.0),
}  # fmt: skip


def rows(d4, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (254.51, 3.2, 1.5831),  # 1
        (11.31, 11.0, None),
        (102.36, 3.0, 1.5254),
        (137.21, d4, None),
        (0.0, 1.3, 1.6031),  # 5
        (19.94, 3.3, None),
        (-67.95, 1.2, 1.6031),
        (51.37, 0.1, None),
        (23.52, 3.5, 1.6889),
        (-318.08, d10, None),  # 10
        (0.0, 0.7, None),
        (16.25, 3.3, 1.6034),
        (-20.74, 1.0, 1.4875),
        (235.14, 0.4, None),
        (26.13, 2.8, 1.4875),  # 15
        (-20.5, 1.2, 1.883),
        (12.41, 3.5, 1.4875),
        (-33.25, 0.2, None),
        (56.07, 4.3, 1.4875),
        (-10.22, 1.2, 1.7859),  # 20
        (66.6, 0.3, None),
        (51.13, 7.3, 1.497),
        (-12.25, d23, None),  # 23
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
