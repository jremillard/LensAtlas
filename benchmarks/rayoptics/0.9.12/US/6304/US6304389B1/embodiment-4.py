"""Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.57 to 4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (2.48829, 0.32269, 0.306),
    2: (1.46045, 0.90441, 0.306),
    3: (0.36407, 2.66504, 0.306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.121469, -0.182268, 0.421168, -0.389534),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (2.9394, 0.1578, 1.72916),  # 1
        (1.0611, 0.3519, None),
        (-5.0841, 0.1335, 1.48749),
        (2.2896, 0.0789, None),
        (1.5413, 0.2791, 1.84666),  # 5
        (2.5303, d6, None),
        (0.0, 0.1214, None),
        (4.0796, 0.267, 1.804),
        (-4.0796, 0.0243, None),
        (1.0805, 0.4005, 1.60342),  # 10
        (-3.3901, 0.4248, 1.84666),
        (0.9223, 0.1092, None),
        (3.7115, 0.2184, 1.48749),
        (36.4061, 0.625, None),
        (2.5702, 0.3883, 1.804),  # 15
        (34.6151, d16, None),
        (7.7356, 0.3034, 1.66547),
        (-5.1578, 0.1214, None),
        (0.0, 0.4053, 1.5168),
        (0.0, d20, None),  # 20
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
print(json.dumps(out))
