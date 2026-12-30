"""Zoom lens, 10 elements, 29.03 to 78 mm, f/3.2 to 7.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (8.6, 10.27, 7.741299),
    2: (4.48, 5.66, 22.97793),
    3: (0.6, 3.2, 44.60311),
}

ASPHERES = {  # surface: K, A4, A6
    10: (2.18347, 2.91183e-05, 2.13663e-07),
    14: (1.21531, 6.68984e-05, 4.38218e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-55.841, 1.0, 1.7725),  # 1
        (71.021, 0.9, None),
        (26.856, 1.0, 1.8061),
        (14.389, 1.84, None),
        (17.921, 5.0, 1.6727),  # 5
        (63.437, d6, None),
        (24.325, 3.5, 1.51633),
        (-2890.511, 0.3, None),
        (22.0, 2.0, 1.492),
        (23.0, 1.0, None),  # 10
        (39.561, 1.81, 1.72825),
        (13.827, 6.11, 1.51633),
        (-18.502, d13, None),
        (-26.0, 2.0, 1.492),
        (-28.0, 0.5, None),  # 15
        (-247.293, 5.5, 1.76182),
        (-36.325, 3.8, None),
        (-11.996, 1.2, 1.7725),
        (-3693.295, d19, None),  # 19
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
