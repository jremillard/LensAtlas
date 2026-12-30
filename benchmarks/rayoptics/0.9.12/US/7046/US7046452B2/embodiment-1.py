"""Zoom lens, 6 elements, 7.5 to 27.5 mm, f/2.9 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.37  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (23.36, 8.21, 4.59, 0.014122),
    2: (9.27, 13.48, 6.3, 0.01965),
    3: (3.03, 29.21, 3.66, 0.034411),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0362103, -0.00060583379, 0.00040174116, 0.00014730508, -0.00012629818, 3.2022613e-05, -3.9131878e-06, 2.3608273e-07, -5.6498884e-09),
    2: (-2.761466, -0.00060238634, 0.0013114492, 0.00010015586, -0.00010377569, 1.5186198e-05, 6.0789718e-07, -2.7421593e-07, 1.5088e-08),
    9: (7.1469301, -0.0018330303, -0.00067162676, -0.0002444334, -0.0002340767, 7.2735733e-05, -3.9351025e-06, -1.2144146e-06, -1.9886882e-07),
    10: (-7.1871509, -0.0025314989, 0.0039248926, -0.0013206635, 0.00018171921, -1.0381765e-05, 1.0167e-06, -1.8806586e-07, -2.4605965e-08),
    11: (0.026336, -0.0043344289, 0.0017373363, 5.3891898e-05, -0.00020677963, 4.9374395e-05, -2.4986445e-06, -3.7585794e-07, 3.3987733e-08),
    12: (-0.0167865, -0.0054290344, 0.0036620029, -0.0012511728, 0.00024238233, -2.7369776e-05, 1.346187e-06, 1.7729211e-07, -2.6259422e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (104.7414, 1.3, 1.80348),  # 1
        (7.0001, 3.02, None),
        (11.8143, 2.05, 1.92286),
        (21.5413, d4, None),
        (0.0, 0.4, None),  # 5
        (7.1369, 4.51, 1.58913),
        (-14.1, 0.55, 1.84666),
        (-63.918, 1.75, None),
        (10.7864, 1.05, 1.68458),
        (7.4718, d10, None),  # 10
        (30.0271, 1.64, 1.56865),
        (-219.3569, d12, None),
        (0.0, 1.08, 1.5168),
        (0.0, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
