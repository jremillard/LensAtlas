"""Zoom lens, 13 elements, 1 to 9.55 mm, f/1.85 to 2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.19, 4.12, 1.33, 0.7, 0.2556033),
    2: (3.17, 1.14, 0.63, 1.4, 0.2641255),
    3: (3.73, 0.58, 1.06, 0.97, 0.2715242),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.61343, 0.0832025, -0.0174617, 0.00965404, 0.00665385, -0.000359193),
    13: (1015.26, 0.0288979, 0.00201318, 0.0170037, -0.00152363, 0.00859177),
    16: (-13.4586, 0.131318, -0.0334354, -0.212696, 0.385585, -0.206411),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.319, 0.37, 1.84666),  # 1
        (5.514, 1.92, 1.696797),
        (-50.721, 0.06, None),
        (4.615, 0.91, 1.696797),
        (11.76, d5, None),  # 5
        (9.938, 0.19, 1.882997),
        (1.363, 0.64, None),
        (-1.784, 0.19, 1.743997),
        (1.675, 0.79, 1.84666),
        (-8.099, d10, None),  # 10
        (0.0, 0.35, None),
        (1.49, 0.93, 1.583126),
        (-79.68, 0.05, None),
        (2.15, 0.21, 1.84666),
        (1.317, d15, None),  # 15
        (2.181, 0.91, 1.583126),
        (-1.765, 0.19, 1.84666),
        (-4.269, d18, None),
        (0.0, 0.62, 1.5168),
        (0.0, 0.29, 1.55232),  # 20
        (0.0, 0.19, 1.55671),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
