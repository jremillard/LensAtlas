"""Zoom lens, 13 elements, 8.2 to 47.6 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.41  # no value depends on it

POSITIONS = {  # d7, d13, d15, d25
    1: (1.5, 12.6089, 13.7773, 12.970921),
    2: (14.3594, 2.0003, 11.5265, 12.970658),
    3: (20.9764, 5.7098, 1.2, 12.971096),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.9769e-05, -5.8163e-09),
    20: (0.0, -0.00018948, -1.8455e-06),
    23: (0.0, 4.5379e-05, -3.1022e-06),
}  # fmt: skip


def rows(d7, d13, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (102.188, 1.8, 1.84666),  # 1
        (51.8853, 5.9, 1.48749),
        (-1535.8212, 0.1, None),
        (49.2677, 5.0, 1.497),
        (1888.7493, 0.1, None),  # 5
        (28.7046, 5.0, 1.497),
        (82.483, d7, None),
        (106.3574, 1.0, 1.726),
        (9.5176, 5.0884, None),
        (-40.6272, 1.0, 1.726),  # 10
        (26.9286, 0.2, None),
        (17.5667, 3.0, 1.7847),
        (-129.1473, d13, None),
        (-23.4685, 1.0, 1.497),
        (53.6635, d15, None),  # 15
        (0.0, 1.0, None),
        (10.8941, 3.7165, 1.741),
        (-39.3388, 0.8, 1.6668),
        (22.5679, 0.1, None),
        (13.9111, 2.0007, 1.618),  # 20
        (63.5195, 2.6924, None),
        (-163.0838, 1.1, 1.74),
        (8.3648, 0.6817, None),
        (12.0935, 2.0, 1.741),
        (-20.106, d25, None),  # 25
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
