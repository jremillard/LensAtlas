"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.8, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (17.174, 4.512, 1.4, 2.436332),
    2: (6.932, 9.33, 1.446, 2.421358),
    3: (1.025, 17.718, 1.493, 2.407336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.352447, -0.000361595, -1.06755e-05, 3.65593e-07, -1.52518e-08),
    8: (-0.0916294, -0.000141292, -5.99004e-07, -2.10559e-07, 9.17323e-09),
    14: (0.0, 7.70937e-05, -5.76775e-06, 1.61394e-06, -1.34706e-07),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (14.509, 1.1, 1.7725),  # 1
        (5.731, 2.228, None),
        (49.402, 1.06, 1.60602),
        (8.567, 2.162, None),
        (13.079, 2.0, 1.74077),  # 5
        (63.33, d6, None),
        (0.0, 1.0, None),
        (8.297, 2.0, 1.60602),
        (0.0, 1.216, None),
        (9.349, 2.227, 1.6968),  # 10
        (40.37, 0.91, 1.80518),
        (5.412, 1.0, None),
        (14.782, 1.7, 1.60602),
        (-37.989, d14, None),
        (19.235, 1.56, 1.5168),  # 15
        (-152.973, d16, None),
        (0.0, 2.26, 1.5168),
        (0.0, d18, None),  # 18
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
