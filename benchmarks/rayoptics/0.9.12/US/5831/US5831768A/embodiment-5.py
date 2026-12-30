"""Zoom lens, 13 elements, 38.794 to 153.2222 mm, f/3.9 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1349, 4.4061, 3.1288, 16.8012, 9.0593),
    2: (12.551, 2.4325, 5.1024, 8.94, 30.721),
    3: (24.9955, 1.2558, 6.2791, 1.8774, 70.1322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.1495e-05, -4.1308e-08, -1.68e-09, 1.0232e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.3723, 4.019, 1.48749),  # 1
        (-41.3728, 1.381, 1.86074),
        (-63.506, d3, None),
        (-40.8258, 1.13, 1.79668),
        (21.8873, 0.88, None),  # 5
        (18.8014, 3.14, 1.78472),
        (-125.2349, 1.005, None),
        (-20.9542, 1.13, 1.79668),
        (-221.6574, d9, None),
        (437.8482, 2.135, 1.5168),  # 10
        (-20.1039, d11, None),
        (0.0, 2.26, None),
        (-44.4771, 1.256, 1.58518),
        (-62.7167, 0.377, None),
        (28.0309, 3.391, 1.48749),  # 15
        (-14.9351, 1.256, 1.86074),
        (-24.7823, 2.009, None),
        (-24.3656, 1.633, 1.49108),
        (-20.8522, d19, None),
        (-62.9139, 3.14, 1.80518),  # 20
        (-22.4198, 0.251, None),
        (-53.4113, 1.256, 1.79668),
        (-214.28, 4.27, None),
        (-15.0687, 1.507, 1.77279),
        (-827.983, d25, None),  # 25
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
