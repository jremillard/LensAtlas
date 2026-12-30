"""Zoom lens, 10 elements, 7.964 to 38.463 mm, f/2.81 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 19.1, 7.64, 2.18),
    2: (11.18, 7.68, 9.77, 4.37),
    3: (20.49, 1.8, 17.57, 2.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.806, -1.99973e-09, 1.19364e-08, -3.01523e-08, 0.0),
    12: (-22.194, -1.02289e-11, 1.12572e-08, -1.88817e-09, 0.0),
    17: (0.0, -4.79706e-13, 8.43506e-14, -2.26626e-12, 1.27028e-10),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (33.302, 1.0, 1.84666),  # 1
        (19.902, 3.6, 1.717),
        (-10505.082, d3, None),
        (197.422, 0.85, 1.816),
        (8.612, 2.0, None),  # 5
        (65.254, 0.8, 1.90366),
        (13.669, 0.8, None),
        (12.087, 2.2, 1.92286),
        (43.061, d9, None),
        (0.0, 1.0, None),  # 10
        (10.627, 2.3, 1.6935),
        (-33.162, 0.1, None),
        (5.8, 2.5, 1.497),
        (11.64, 0.01, 1.56384),
        (11.64, 0.8, 1.84666),  # 15
        (4.35, d16, None),
        (12.332, 2.3, 1.52542),
        (-260808.0, d18, None),
        (0.0, 0.95, 1.54771),
        (0.0, 0.6, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 22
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
