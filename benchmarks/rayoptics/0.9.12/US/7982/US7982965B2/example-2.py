"""Zoom lens, 9 elements, 10.25 to 29.3 mm, f/3.57 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d16, d18
    1: (27.5704, 13.4226, 5.400111),
    2: (11.2409, 20.9643, 5.400143),
    3: (1.5175, 33.8011, 5.400257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.4287, -3.5184e-06, -2.7293e-08, 0.0, 0.0),
    2: (-1.1452, 0.00014798, 3.7193e-07, 1.9371e-09, 2.4306e-12),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (28.6241, 2.3, 1.85135),  # 1
        (8.7, 5.5, None),
        (350.5666, 1.0, 1.744),
        (26.2601, 1.2515, None),
        (19.1923, 4.0078, 1.84666),  # 5
        (81.1513, d6, None),
        (28.5021, 2.0, 1.83481),
        (10.2213, 2.5, 1.618),
        (-39.1851, 2.1349, None),
        (0.0, 0.5, None),  # 10
        (11.3103, 3.7408, 1.741),
        (19.5341, 1.0, 1.66755),
        (11.656, 2.1116, None),
        (70.0187, 2.0295, 1.883),
        (9.0005, 2.8, 1.603),  # 15
        (-18.3602, d16, None),
        (0.0, 3.07, 1.5168),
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
