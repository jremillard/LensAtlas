"""Zoom lens, 14 elements, 76.61 to 290.12 mm, f/4.27 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d19, d24
    1: (7.64, 33.01, 0.76, 21.16, 39.127833),
    2: (36.6, 18.22, 15.55, 15.53, 44.744237),
    3: (62.65, -0.16, 33.93, -0.54, 60.835405),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -4.84997e-09, -3.68157e-12),
}  # fmt: skip


def rows(d6, d10, d14, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (119.523, 0.5, 1.784723),  # 1
        (62.741, 6.16, 1.51633),
        (1157.754, 0.2, None),
        (78.102, 4.5, 1.51633),
        (321.409, 2.19, 1.63555),  # 5
        (1098.172, d6, None),
        (-174.22, 3.64, 1.834807),
        (27.885, 6.49, None),
        (40.553, 4.38, 1.846659),
        (192.559, d10, None),  # 10
        (0.0, 10.19, None),
        (-257.189, 2.2, 1.805181),
        (102.408, 4.11, 1.517417),
        (-35.099, d14, None),
        (89.06, 4.32, 1.48749),  # 15
        (-28.697, 1.62, 1.834),
        (-121.29, 0.47, None),
        (56.215, 3.99, 1.571351),
        (-79.475, d19, None),
        (1487.422, 2.37, 1.743198),  # 20
        (34.244, 2.41, None),
        (-103.195, 1.39, 1.712995),
        (38.205, 2.2, 1.728249),
        (-1721.772, d24, None),  # 24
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
