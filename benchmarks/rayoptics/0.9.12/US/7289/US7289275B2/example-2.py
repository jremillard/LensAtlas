"""Zoom lens, 7 elements, 5.2 to 19.4 mm, f/3.38 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (16.8, 3.12, 4.56, 0.751009),
    2: (2.94, 17.24, 3.28, 0.721862),
    3: (1.8, 21.45, 2.69, 0.719375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.77797, 0.00166314, -1.23495e-05, 3.81177e-07, -4.17703e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (41.517, 1.2, 1.68343),  # 1
        (4.534, 2.7, None),
        (7.97, 2.0, 1.84666),
        (12.658, d4, None),
        (0.0, 0.7, None),  # 5
        (7.558, 1.95, 1.48749),
        (-34.663, 0.28, None),
        (6.322, 2.05, 1.638539),
        (-7.499, 1.5, 1.834),
        (4.833, 0.83, None),  # 10
        (20.441, 1.5, 1.696797),
        (-21.202, d12, None),
        (46.14, 1.25, 1.834807),
        (-35.618, d14, None),
        (0.0, 0.81, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
