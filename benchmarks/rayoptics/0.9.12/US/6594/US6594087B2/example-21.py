"""Zoom lens, 16 elements, 7.146 to 50.05 mm, f/2 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21, d24, d29
    1: (1.375, 50.65754, 21.3352, 2.74731, 7.02907, 2.75),
    2: (21.94583, 14.25486, 12.38223, 5.18781, 7.05019, 9.0105),
    3: (42.47373, 5.45806, 5.88901, 10.57, 6.86418, 10.53508),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -9.7269e-06, -1.1309e-07, 6.4969e-10, 0.0),
    19: (0.0, -7.1713e-06, -1.9289e-09, -3.9414e-11, 2.4197e-13),
    26: (0.0, -5.419e-07, -2.7019e-08, -3.8924e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (104.3405, 2.2, 1.84666),  # 1
        (59.5725, 11.0, 1.497),
        (-1321.3547, 0.275, None),
        (47.596, 6.1875, 1.6968),
        (136.8909, d5, None),  # 5
        (140.668, 1.901, 1.8061),
        (13.7491, 6.1875, None),
        (-60.0958, 1.65, 1.834),
        (61.9207, 4.125, None),
        (-21.5206, 1.375, 1.6393),  # 10
        (56.5075, 3.4375, None),
        (96.6074, 5.5, 1.801),
        (-25.9673, d13, None),
        (0.0, 2.75, None),
        (-40.0734, 1.2375, 1.60311),  # 15
        (-78.4453, d16, None),
        (34.7554, 4.8125, 1.80809),
        (1028.4306, 0.2062, None),
        (60.9355, 4.4, 1.8061),
        (-29.1117, 1.375, 1.84666),  # 20
        (127.3373, d21, None),
        (32.2756, 2.75, 1.60342),
        (145.1897, 1.375, 1.7725),
        (16.7202, d24, None),
        (33.517, 7.5625, 1.497),  # 25
        (-27.9038, 0.2062, None),
        (69.1174, 1.375, 1.84666),
        (19.6221, 6.1875, 1.497),
        (-57.6668, d29, None),
        (0.0, 23.375, 1.51633),  # 30
        (0.0, 1.375, None),
        (0.0, 2.2, 1.54771),
        (0.0, 1.375, None),
        (0.0, 1.0313, 1.523),
        (0.0, 3.2477, None),  # 35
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
