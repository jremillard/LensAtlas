"""Zoom lens, 8 elements, 52.4 to 9.25 mm, f/2.16 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (28.686, 3.0, 5.8, 5.0, 7.539885),
    2: (10.817, 20.869, 3.737, 7.063, 7.539659),
    3: (2.001, 29.686, 5.715, 5.085, 7.53984),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00014724, 3.9708e-07, -4.094e-08),
    17: (0.0, 6.6529e-06, 4.7942e-08, -1.2138e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (30.859, 1.5, 1.84666),  # 1
        (20.315, 1.4, None),
        (21.694, 5.3, 1.713),
        (18853.695, d4, None),
        (-49.866, 1.1, 1.7725),  # 5
        (8.688, 2.5, None),
        (13.913, 3.4, 1.84666),
        (24.536, d8, None),
        (0.0, d9, None),
        (33.956, 2.8, 1.713),  # 10
        (-81.878, 0.1, None),
        (12.759, 4.0, 1.7725),
        (57.935, 0.7, None),
        (-222.389, 3.2, 1.80518),
        (9.752, 1.5, None),  # 15
        (22.195, 3.0, 1.7725),
        (-36.519, d17, None),
        (0.0, 5.0, 1.5168),
        (0.0, d19, None),  # 19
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
