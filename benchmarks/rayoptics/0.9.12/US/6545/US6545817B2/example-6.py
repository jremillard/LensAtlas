"""Projector zoom lens, 11 elements, 17 to 14.4 mm, f/2.36 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d10, d14, d24
    1: (5.007, 10.868, 7.417, 9.016505),
    2: (6.987, 11.332, 4.973, 9.016583),
    3: (10.68, 10.864, 1.748, 9.01664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.64645, 5.2672e-06, -1.7983e-08, 5.9083e-11, -8.358e-14),
}  # fmt: skip


def rows(d6, d10, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (57.432, 3.0, 1.5168),  # 1
        (26.599, 3.918, None),
        (26.88, 4.0, 1.5251),
        (17.0, 12.385, None),
        (62.713, 2.0, 1.5168),  # 5
        (23.365, d6, None),
        (30.942, 6.727, 1.7552),
        (2403.095, 0.3, None),
        (17.895, 6.566, 1.62041),
        (10.383, d10, None),  # 10
        (0.0, 1.586, None),
        (46.264, 3.0, 1.7552),
        (22.335, 8.0, 1.5168),
        (-16.372, d14, None),
        (-23.15, 2.0, 1.7552),  # 15
        (59.938, 2.252, None),
        (-89.916, 4.479, 1.62041),
        (-28.43, 0.3, None),
        (119.51, 5.945, 1.62041),
        (-54.023, 0.3, None),  # 20
        (52.896, 7.932, 1.717),
        (-75.484, 2.0, None),
        (0.0, 21.0, 1.5168),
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
