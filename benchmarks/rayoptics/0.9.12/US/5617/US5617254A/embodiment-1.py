"""Zoom lens, 6 elements, 35.959 to 67.896 mm, f/4.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.773, 11.51341),
    2: (5.418, 25.2561),
    3: (2.274, 43.98924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.84283, -0.000103991, 7.35304e-08, -4.49879e-08, 1.1155e-09),
    10: (4.13513, 8.64254e-05, 5.31203e-07, 5.0822e-09, 7.46982e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (11.331, 1.83, 1.53172),  # 1
        (18.864, 1.36, None),
        (-12.838, 1.0, 1.8061),
        (-115.806, 0.47, None),
        (-45.131, 2.17, 1.51823),  # 5
        (-15.633, 0.1, None),
        (44.616, 2.4, 1.5168),
        (-13.5, 0.5, None),
        (0.0, d9, None),
        (-23.332, 1.88, 1.80518),  # 10
        (-18.102, 4.52, None),
        (-9.847, 1.5, 1.7433),
        (-36.272, d13, None),  # 13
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
