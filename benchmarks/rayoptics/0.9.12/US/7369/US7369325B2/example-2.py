"""Zoom lens, 11 elements, 6.455 to 61 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d25
    1: (1.2377, 19.86637, 5.97265, 1.30843, 2.492541),
    2: (23.861, 5.07968, 8.7177, 5.1017, 2.492488),
    3: (28.52458, 0.65039, 19.29477, 1.31355, 2.492344),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.1323, 2.0814e-06, -6.5176e-08),
    13: (-2.0071, -6.7893e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (162.5689, 1.2, 2.0033),  # 1
        (46.7928, 3.8, 1.518601),
        (-68.1499, 0.1, None),
        (31.3282, 2.5, 1.748099),
        (99.7504, d5, None),  # 5
        (-457.776, 1.0, 1.76684),
        (6.5782, 2.5, None),
        (-21.3438, 1.0, 1.816),
        (36.7963, 0.3, None),
        (15.2216, 2.0, 1.808095),  # 10
        (-79.6271, d11, None),
        (0.0, 0.5, None),
        (12.494, 2.1, 1.58313),
        (-25.9498, 0.1, None),
        (5.4588, 2.8, 1.49782),  # 15
        (32.2366, 1.0, 1.85026),
        (4.6464, 1.1, None),
        (27.9391, 1.7, 1.49782),
        (-30.2282, d19, None),
        (11.3835, 1.7, 1.49782),  # 20
        (34.897, d21, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d25, None),  # 25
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
