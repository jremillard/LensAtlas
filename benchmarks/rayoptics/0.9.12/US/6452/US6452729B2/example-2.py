"""Zoom lens for a digital camera, 9 elements, 4.45 to 12.7 mm, f/2.67 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d19, d21
    1: (12.829, 1.274, 1.998, 1.2007),
    2: (4.984, 5.149, 1.556, 1.2022),
    3: (1.0, 10.638, 0.7, 1.2056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00030044, -1.6934e-05, 3.014e-07),
    4: (0.0, -0.00019783, -2.4114e-05, 1.9804e-07),
    15: (0.0, 0.0016258, 4.8852e-05, 2.9045e-06),
    16: (0.0, -0.00077998, -6.2254e-05, 4.8012e-06),
    17: (0.0, 0.00046037, -6.4216e-05, 3.9644e-06),
}  # fmt: skip


def rows(d6, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (14.632, 1.2, 1.63854),  # 1
        (5.291, 3.121, None),
        (-50.614, 0.8, 1.522),
        (8.793, 1.254, None),
        (13.002, 1.5, 1.84666),  # 5
        (47.454, d6, None),
        (0.0, 0.6, None),
        (9.785, 1.718, 1.7545),
        (90.532, 0.1, None),
        (6.759, 2.391, 1.7545),  # 10
        (-55.645, 0.01, None),
        (-55.645, 0.8, 1.84666),
        (6.185, 1.008, None),
        (11.519, 1.5, 1.522),
        (47.508, d15, None),  # 15
        (-50.0, 1.0, 1.522),
        (54.977, 0.5, None),
        (-37.7, 1.697, 1.7433),
        (-8.717, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
