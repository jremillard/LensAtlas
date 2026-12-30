"""Zoom lens, 7 elements, 6.7 to 37.9 mm, f/1.83 to 2.099. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (20.627, 1.65, 6.0, 3.75, 2.910709),
    2: (12.167, 10.109, 2.689, 7.061, 2.912496),
    3: (1.15, 21.127, 4.81, 4.94, 2.912157),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00026272, -7.3085e-07, 2.1844e-07, -7.2289e-09, 1.8247e-10),
    11: (0.0, 5.1455e-05, 2.8732e-06, -2.1825e-07, 6.9571e-09, -7.7985e-11),
    14: (0.0, 0.00022652, 3.2145e-06, -8.3194e-07, 7.6761e-08, -1.9746e-09),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (21.417, 1.3, 1.8335),  # 1
        (15.382, 1.1, None),
        (16.822, 4.2, 1.6968),
        (-9389.667, d4, None),
        (-46.261, 1.0, 1.7545),  # 5
        (6.613, 2.3, None),
        (19.627, 2.2, 1.84666),
        (46.479, d8, None),
        (0.0, d9, None),
        (11.299, 3.2, 1.7725),  # 10
        (56.187, 4.5, None),
        (23.422, 1.3, 1.8335),
        (7.795, 3.2, 1.7725),
        (1772.61, d14, None),
        (0.0, 5.5, 1.5168),  # 15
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
