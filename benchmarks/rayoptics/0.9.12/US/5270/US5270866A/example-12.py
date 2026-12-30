"""Zoom lens, 9 elements, 36 to 67.9 mm, f/3.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (7.4, 8.44, 10.43117),
    2: (3.0, 6.27, 19.3239),
    3: (2.43, 1.87, 37.32788),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 4.062e-05, -1.011e-05, -1.887e-05, 3.103e-07, -1.151e-07, -3.411e-09, 4.735e-10, 2.694e-11, -5.007e-12),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-48.92, 1.2, 1.72),  # 1
        (33.35, 0.13, None),
        (17.6, 2.95, 1.68893),
        (27.81, d4, None),
        (21.83, 3.42, 1.57135),  # 5
        (-40.38, 0.18, None),
        (12.73, 2.92, 1.57135),
        (33.66, 0.77, None),
        (-42.35, 1.98, 1.84666),
        (13.66, 0.73, None),  # 10
        (21.97, 2.29, 1.68893),
        (-23.54, 1.2, None),
        (0.0, d13, None),
        (-33.98, 3.16, 1.68893),
        (-12.34, 1.26, None),  # 15
        (-11.68, 1.0, 1.7725),
        (-39.09, 2.4, None),
        (-13.02, 1.27, 1.7725),
        (-22.84, d19, None),  # 19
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
