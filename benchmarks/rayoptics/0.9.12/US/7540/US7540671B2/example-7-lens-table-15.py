"""Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13, d15
    1: (0.25, 5.38, 1.16, 0.3, 3.87, 0.728595),
    2: (1.67, 3.17, 0.15, 1.42, 4.53, 0.707354),
    3: (2.81, 0.15, 0.1, 2.02, 5.87, 0.722687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000287331, -1.36425e-05, -2.10759e-07, 0.0),
    3: (-6.859, -0.000646103, 6.43816e-05, -2.35771e-06, 0.0),
    8: (0.202, -0.00423004, -0.000562239, 1.16888e-05, -2.46485e-05),
    11: (-0.93, 0.0138536, 0.0016523, 0.00014806, 0.0),
    12: (-4.825, 0.00127515, 0.00012367, -2.14636e-05, 0.0),
}  # fmt: skip


def rows(d2, d6, d7, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (12.875, 1.22, 1.497),  # 1
        (-11.898, d2, None),
        (-6.694, 0.6, 1.816),
        (4.386, 0.38, None),
        (5.629, 0.78, 1.84666),  # 5
        (15.581, d6, None),
        (0.0, d7, None),
        (2.89, 2.0, 1.72916),
        (-7.475, 0.1, None),
        (-40.151, 0.6, 1.84666),  # 10
        (3.043, d11, None),
        (8.251, 0.65, 1.84666),
        (110.712, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
