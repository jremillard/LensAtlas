"""Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (26.543, 1.5, 8.4, 6.0, 5.561662),
    2: (13.773, 14.269, 6.057, 8.343, 5.561583),
    3: (1.0, 27.042, 9.01, 5.39, 5.560789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 6.4988e-05, -1.111e-06, 7.3647e-09),
    20: (0.0, 0.00041342, -1.3176e-06, 1.6445e-07),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (59.172, 1.7, 1.84666),  # 1
        (31.153, 5.1, 1.691),
        (291.6, 0.1, None),
        (31.175, 3.3, 1.691),
        (88.623, d5, None),  # 5
        (71.429, 1.0, 1.7725),
        (10.066, 3.6, None),
        (-27.794, 1.0, 1.7725),
        (13.477, 1.4, None),
        (17.486, 2.8, 1.7552),  # 10
        (-92.197, d11, None),
        (0.0, d12, None),
        (12.307, 4.3, 1.60311),
        (111.007, 0.1, None),
        (12.109, 3.2, 1.67),  # 15
        (42.779, 0.5, None),
        (362.989, 1.4, 1.84666),
        (11.964, 1.4, None),
        (13.755, 2.2, 1.58913),
        (98.522, d20, None),  # 20
        (0.0, 4.0, 1.5168),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
