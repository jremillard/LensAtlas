"""Zoom lens, 16 elements, 10.31023 to 19.4 mm, f/4.6301 to 5.83553. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d10, d16, d19, d21, d23, d28, d30
    1: (26.1646, 1.80195, 1.45964, 0.6974, 5.72006, 36.69978, 0.103288),
    2: (9.84165, 1.80195, 2.6478, 0.6974, 4.5319, 44.28838, 0.106983),
    3: (1.87301, 1.80195, 3.18161, 0.6974, 3.99809, 52.07794, 0.111578),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.9613, -1.01e-05, -2.98e-08, 1.59e-10, 2.68e-13),
    4: (-0.7918, -3.6e-06, 8.87e-08, 2.1e-10, -2.3e-13),
    25: (0.0, 5.63e-05, 4.89e-08, -2.05e-09, 3.5e-11),
}  # fmt: skip


def rows(d10, d16, d19, d21, d23, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (72.1955, 2.4, 1.7725),  # 1
        (18.1031, 0.2, 1.56093),
        (12.8098, 13.5, None),
        (38.7281, 0.2, 1.55389),
        (33.8, 1.5, 1.8061),  # 5
        (15.4815, 6.41, None),
        (-213.939, 1.3, 1.6968),
        (48.4224, 0.1, None),
        (25.7571, 4.15, 1.71736),
        (-228.544, d10, None),  # 10
        (25.4457, 2.55, 1.72825),
        (-15.8585, 0.8, 1.91082),
        (28.6288, 1.92, None),
        (-195.244, 1.58, 1.5168),
        (-24.949, 1.45, None),  # 15
        (0.0, d16, None),
        (21.5531, 3.28, 1.53172),
        (-15.0486, 0.9, 1.91082),
        (-23.5039, d19, None),
        (-112.948, 0.8, 1.91082),  # 20
        (28.2311, d21, None),
        (18.6211, 1.83, 1.5168),
        (77.6694, d23, None),
        (-59.8503, 1.36, 1.5311),
        (-34.4312, 0.6, None),  # 25
        (-136.828, 0.8, 1.91082),
        (21.0189, 5.6, 1.48749),
        (-15.2735, d28, None),
        (0.0, 2.0, 1.5168),
        (0.0, d30, None),  # 30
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
