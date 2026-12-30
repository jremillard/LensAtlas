"""Zoom lens, 9 elements, 25.1996 to 66.4955 mm, f/4.1 to 7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d18
    1: (2.6181, 2.0702, 6.1747, 7.3743),
    2: (5.9393, 1.4874, 3.0507, 17.7474),
    3: (9.2998, 0.9949, 1.6591, 26.0941),
    4: (13.0948, 0.4, 0.6, 36.3017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.8008e-05, 7.4144e-07, -7.0982e-08, 1.5777e-09),
    14: (0.0, 0.00029057, 7.6385e-08, 2.1196e-08, -2.1511e-10),
    15: (-5.0, 0.00011526, 3.1332e-06, -6.3442e-08, 3.6081e-10),
    16: (0.0, 3.8229e-05, 3.3205e-06, -4.1121e-08, 1.0853e-10),
}  # fmt: skip


def rows(d4, d8, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-348.2231, 0.9, 1.84666),  # 1
        (99.6503, 0.1, None),
        (27.0051, 2.25, 1.5168),
        (-236.9442, d4, None),
        (-22.0736, 0.8, 1.7433),  # 5
        (12.4558, 0.45, None),
        (12.6126, 1.5, 1.80518),
        (29.9444, d8, None),
        (0.0, 0.85, None),
        (13.6986, 1.5, 1.76182),  # 10
        (7.8645, 4.0, 1.755),
        (41.627, 0.9, None),
        (16.2878, 3.3, 1.5168),
        (-21.2845, d14, None),
        (-28.5714, 2.6, 1.68893),  # 15
        (-24.2733, 4.45, None),
        (-9.7033, 1.0, 1.755),
        (-53.0382, d18, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
