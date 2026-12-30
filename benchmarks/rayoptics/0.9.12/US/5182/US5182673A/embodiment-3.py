"""Zoom lens, 10 elements, 36.496 to 101.979 mm, f/2.87 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (28.852, 7.128255),
    2: (11.826, 16.83309),
    3: (0.938, 34.17516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.179177, -3.612813e-06, 3.874821e-09, 2.971765e-10, 1.76706e-12),
    18: (-0.718998, -1.85024e-06, -3.234995e-08, 3.320808e-10, -6.586454e-13),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-69.698, 0.8, 1.883),  # 1
        (37.077, 0.928, None),
        (39.268, 3.589, 1.84666),
        (467.492, d4, None),
        (21.197, 6.6, 1.63854),  # 5
        (-31.186, 0.8, 1.834),
        (-177.85, 1.478, None),
        (0.0, 1.685, None),
        (18.309, 3.731, 1.497),
        (-75.042, 1.184, None),  # 10
        (-40.565, 0.888, 1.8503),
        (14.872, 0.1, None),
        (14.646, 10.0, 1.59551),
        (-12.062, 1.435, 1.816),
        (-23.162, 11.152, None),  # 15
        (-12.511, 6.131, 1.755),
        (76.754, 3.756, 1.84666),
        (-85.092, d18, None),  # 18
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
