"""Zoom lens, 9 elements, 35 to 70 mm, f/4.06 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d18
    1: (2.413, 8.872, 6.381868),
    2: (6.323, 4.961, 17.63659),
    3: (9.146, 2.139, 32.48002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 7.7404e-05, -1.4976e-06, 4.6999e-08, -5.8373e-10),
}  # fmt: skip


def rows(d3, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.1053, 0.95, 1.76182),  # 1
        (8.6794, 3.1673, 1.62374),
        (15.4079, d3, None),
        (0.0, 1.2803, None),
        (-12.1406, 0.7107, 1.58904),  # 5
        (-50.4567, 0.1, None),
        (12.7936, 2.3159, 1.6727),
        (12.1983, 0.4071, None),
        (27.9667, 2.0993, 1.51633),
        (-19.5626, 1.8038, None),  # 10
        (33.3262, 2.3263, 1.56384),
        (-35.3802, d12, None),
        (-13.5443, 1.5848, 1.84666),
        (-12.5442, 0.1163, None),
        (-21.0657, 1.38, 1.7725),  # 15
        (-111.9229, 2.9383, None),
        (-18.0059, 1.58, 1.713),
        (-45.6037, d18, None),  # 18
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
