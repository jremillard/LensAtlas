"""Video zoom lens, 11 elements, 3.52 to 70.44 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.53, 23.9, 7.39, 1.02, 5.202),
    2: (23.06, 1.37, 5.04, 3.37, 5.202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.4401966, -0.0001038386, -2.259916e-07, 3.901238e-09, 1.918904e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (52.147, 0.95, 1.94212),  # 1
        (29.838, 5.26, 1.72682),
        (-542.937, 0.11, None),
        (28.194, 3.28, 1.79766),
        (65.208, d5, None),  # 5
        (82.704, 0.66, 1.82849),
        (7.895, 2.88, None),
        (-10.533, 0.64, 1.77483),
        (6.342, 2.89, 1.82684),
        (128.31, d10, None),  # 10
        (0.0, 1.38, None),
        (22.7988, 2.76, 1.59981),
        (-12.402, 0.41, None),
        (-12.172, 0.95, 1.86152),
        (-17.694, d15, None),  # 15
        (18.941, 2.37, 1.57874),
        (-31.121, d17, None),
        (16.706, 0.85, 1.82686),
        (6.837, 0.64, None),
        (12.8, 2.04, 1.46942),  # 20
        (-12.8, 1.0, None),
        (0.0, 3.7, 1.51633),
        (0.0, d23, None),  # 23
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
out["focal_length_wide"] = focal_length(lens)
print(json.dumps(out))
