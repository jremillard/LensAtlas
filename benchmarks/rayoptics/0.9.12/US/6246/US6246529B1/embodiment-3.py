"""Zoom lens, 11 elements, 20.6 to 34 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d20
    1: (13.769, 9.115, 37.921949),
    2: (1.214, 1.4, 54.873531),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.901e-06, -1.641e-08, -6.366e-11),
    20: (0.0, 3.449e-06, -2.773e-09, -1.103e-10),
}  # fmt: skip


def rows(d7, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (52.836, 1.5, 1.7725),  # 1
        (18.615, 7.023, None),
        (78.317, 1.5, 1.804),
        (22.563, 0.28, 1.53256),
        (18.0, 9.124, None),  # 5
        (36.637, 3.542, 1.84666),
        (85.443, d7, None),
        (57.322, 3.941, 1.51742),
        (-22.964, 1.5, 1.804),
        (-63.439, d10, None),  # 10
        (0.0, 1.652, None),
        (775.294, 2.795, 1.60323),
        (-31.022, 0.3, None),
        (26.81, 4.705, 1.48749),
        (-24.77, 1.5, 1.834),  # 15
        (202.919, 11.111, None),
        (52.016, 1.5, 1.84666),
        (23.807, 1.57, None),
        (-245.653, 3.283, 1.58913),
        (-23.366, d20, None),  # 20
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
print(json.dumps(out))
