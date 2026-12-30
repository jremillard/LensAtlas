"""Zoom lens for a video camera, 11 elements, 4 to 43.67 mm, f/1.84 to 1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.5, 17.0, 5.103, 0.106, 3.698099),
    2: (11.0, 6.5, 0.571, 4.638, 3.607932),
    3: (15.5, 2.0, 4.72, 0.489, 2.860044),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.7910103, 2.218015e-05, -2.6421953e-07, 5.8634288e-09, 3.1351325e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (32.652, 0.915, 1.84666),  # 1
        (19.4208, 6.0414, 1.63854),
        (-1248.3624, 0.2, None),
        (20.9805, 3.6357, 1.63854),
        (63.6048, d5, None),  # 5
        (80.1773, 0.615, 1.72),
        (6.1184, 2.4975, None),
        (-10.0706, 0.5925, 1.72),
        (6.75, 2.0, 1.80518),
        (98.2335, d10, None),  # 10
        (0.0, 1.0, None),
        (15.4481, 3.0, 1.58913),
        (-9.6723, 0.3825, None),
        (-8.1067, 1.0125, 1.84666),
        (-12.8794, d15, None),  # 15
        (43.789, 1.7175, 1.62041),
        (-21.5495, d17, None),
        (10.7743, 0.8025, 1.80518),
        (6.6873, 0.6025, None),
        (12.2002, 2.415, 1.51633),  # 20
        (-19.2098, 1.0, None),
        (0.0, 5.0, 1.51633),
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
