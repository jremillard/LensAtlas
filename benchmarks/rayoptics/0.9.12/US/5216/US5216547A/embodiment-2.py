"""Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (3.476, 9.904, 9.830253),
    2: (7.724, 5.656, 19.632633),
    3: (11.235, 2.145, 32.642595),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.5274e-05, -1.1449e-07, 3.6893e-09),
    13: (0.0, 5.2742e-05, 4.8466e-08, 1.3957e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (13.545, 1.2, 1.80518),  # 1
        (10.919, 3.62, 1.48749),
        (29.011, d3, None),
        (0.0, 2.1, None),
        (-8.861, 1.0, 1.7859),  # 5
        (-16.977, 0.8, None),
        (-28.675, 1.8, 1.51823),
        (-11.268, 0.2, None),
        (0.0, 2.3, 1.58913),
        (-16.007, d10, None),  # 10
        (-49.794, 1.4, 1.62041),
        (-70.759, 3.0, None),
        (-16.161, 1.7, 1.56873),
        (221.317, d14, None),  # 14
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
