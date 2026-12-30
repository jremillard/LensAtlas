"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.79-4.91, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (17.161, 4.701, 1.4, 2.436312),
    2: (6.913, 9.502, 1.439, 2.423324),
    3: (1.0, 17.851, 1.486, 2.407382),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.16819, -0.000121997, -7.99844e-06, 2.6263e-07, -9.14433e-09),
    8: (-0.082258, -0.000197935, -4.6492e-07, -3.66489e-07, 1.76843e-08),
    14: (0.0, 7.30266e-05, 3.24e-06, 4.58094e-07, -6.53756e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.216, 1.1, 1.60602),  # 1
        (6.009, 2.232, None),
        (126.054, 1.06, 1.6968),
        (10.493, 2.358, None),
        (12.417, 2.0, 1.74077),  # 5
        (39.817, d6, None),
        (0.0, 1.0, None),
        (7.452, 2.0, 1.60602),
        (0.0, 1.123, None),
        (10.278, 1.8, 1.6968),  # 10
        (33.095, 0.91, 1.80518),
        (5.378, 1.0, None),
        (15.186, 1.7, 1.60602),
        (-35.466, d14, None),
        (19.169, 1.56, 1.5168),  # 15
        (-142.445, d16, None),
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
