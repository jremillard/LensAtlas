"""Zoom lens, 15 elements, 28.8 to 291 mm, f/3.7 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d23, d30
    1: (3.1536, 29.1283, 6.3125, 39.25575),
    2: (29.5383, 14.9051, 2.3106, 71.096769),
    3: (58.1569, 2.4, 1.0, 97.995436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (10.0, 3.417e-06, 2.4418e-09, -3.5111e-11, 1.7907e-13),
    24: (-6.7212, 1.0672e-05, -4.7687e-08, 1.6611e-10, -2.336e-13),
}  # fmt: skip


def rows(d7, d16, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.5168),  # 1
        (0.0, 3.87, None),
        (88.1069, 2.1, 1.84666),
        (60.2091, 8.65, 1.603),
        (-7599.3615, 0.1, None),  # 5
        (70.5877, 3.65, 1.497),
        (152.8294, d7, None),
        (128.8767, 0.3, 1.55281),
        (117.8333, 1.6, 1.83481),
        (17.9048, 6.2, None),  # 10
        (-39.5006, 1.0, 1.804),
        (98.1734, 0.1, None),
        (39.7284, 4.5, 1.84666),
        (-42.0261, 1.05, None),
        (-25.4767, 1.0, 1.755),  # 15
        (-287.9484, d16, None),
        (0.0, 1.0, None),
        (32.3616, 4.2, 1.603),
        (-331.8602, 0.1, None),
        (31.012, 5.45, 1.497),  # 20
        (-66.603, 1.0, None),
        (-38.6691, 1.0, 1.8061),
        (100.0, d23, None),
        (32.1961, 5.8, 1.58913),
        (-40.6126, 2.85, None),  # 25
        (56.0104, 2.05, 1.83481),
        (21.8451, 3.55, None),
        (59.6688, 7.2, 1.58144),
        (-13.3333, 1.0, 1.83481),
        (-83.1316, d30, None),  # 30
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
