"""Zoom lens, 9 elements, 52.5 to 9.24 mm, f/2.3 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (26.193, 1.5, 6.0, 6.0, 9.100369),
    2: (12.197, 15.497, 2.359, 9.641, 9.102028),
    3: (1.0, 26.693, 5.403, 6.597, 9.102914),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -3.9274e-05, 3.5298e-08, -1.1829e-09),
}  # fmt: skip


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.196, 1.4, 1.84666),  # 1
        (21.038, 1.3, None),
        (22.834, 4.9, 1.713),
        (-248.856, d4, None),
        (68.211, 1.0, 1.7725),  # 5
        (14.779, 2.5, None),
        (-19.082, 1.0, 1.713),
        (21.413, 2.3, 1.84666),
        (275.205, d9, None),
        (0.0, d10, None),  # 10
        (12.851, 4.7, 1.7725),
        (-209.779, 2.3, None),
        (-36.096, 2.0, 1.80518),
        (13.903, 1.7, None),
        (-448.189, 3.0, 1.7425),  # 15
        (-23.591, 0.1, None),
        (25.941, 3.0, 1.7425),
        (-53.27, d18, None),
        (0.0, 4.0, 1.5168),
        (0.0, d20, None),  # 20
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
