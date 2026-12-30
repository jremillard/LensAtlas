"""Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d19
    1: (13.23, 12.266, 7.814413),
    2: (8.31, 3.194, 34.75453),
    3: (0.379, 0.215, 66.53695),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.74275e-06, 1.931299e-07, -1.966416e-09),
    17: (0.0, 2.084409e-05, 2.096973e-07, -6.287605e-10),
}  # fmt: skip


def rows(d4, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-63.083, 1.4, 1.755),  # 1
        (24.354, 1.14, None),
        (25.796, 4.59, 1.64769),
        (827.455, d4, None),
        (21.205, 3.52, 1.713),  # 5
        (-42.52, 0.7, 1.84666),
        (-77.129, 0.9, None),
        (0.0, 0.8, None),
        (17.643, 2.08, 1.56384),
        (74.787, 0.81, None),  # 10
        (-40.77, 3.7, 1.834),
        (15.448, 2.4, None),
        (33.403, 2.56, 1.56384),
        (-21.094, d14, None),
        (-29.037, 4.098, 1.58144),  # 15
        (-15.564, 3.572, None),
        (-13.129, 2.174, 1.8042),
        (1666.86, 3.316, 1.84666),
        (-61.09, d19, None),  # 19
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
