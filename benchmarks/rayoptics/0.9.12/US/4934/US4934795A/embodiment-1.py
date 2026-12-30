"""Zoom lens, 13 elements, 9.22 to 53.49 mm, f/1.23 to 1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (1.495, 17.936, 9.074, 2.227491),
    2: (13.961, 13.544, 1.0, 2.19458),
    3: (19.278, 2.495, 6.732, 2.153346),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-4.077556, -0.0001617108, 1.783292e-06, -6.633698e-09),
}  # fmt: skip


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (60.9222, 1.4, 1.805),  # 1
        (28.471, 9.831, 1.516),
        (-160.333, 0.1, None),
        (29.2124, 6.186, 1.691),
        (217.953, d5, None),  # 5
        (-83.2997, 0.9, 1.834),
        (11.3437, 2.697, None),
        (-20.9476, 0.9, 1.691),
        (10.1285, 3.032, 1.847),
        (84.206, d10, None),  # 10
        (44.8396, 6.309, 1.657),
        (-13.653, 0.9, 1.847),
        (-32.5751, d13, None),
        (0.0, 2.8, None),
        (14.9052, 6.3, 1.697),  # 15
        (-151.528, 5.099, None),
        (-15.4663, 0.95, 1.785),
        (13.4237, 1.88, None),
        (77.5372, 3.0, 1.691),
        (-20.4114, 0.11, None),  # 20
        (19.0474, 4.5, 1.603),
        (-26.2507, 5.0, None),
        (0.0, 7.5, 1.516),
        (0.0, d24, None),  # 24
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
