"""Zoom lens, 16 elements, 28.958 to 241.854 mm, f/4.479 to 7.079. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 20.216, 12.266, 37.77),
    2: (20.99, 9.476, 4.219, 66.612),
    3: (36.428, 1.3, 0.9, 104.453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 4.6153e-06, 1.3769e-08, 7.7541e-13, 1.1702e-13),
    30: (0.0, -2.0263e-05, -4.3287e-08, 1.0137e-11, -9.6379e-13),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (97.202, 2.8, 1.84666),  # 1
        (57.723, 8.5, 1.48749),
        (-279.696, 0.1, None),
        (41.447, 5.15, 1.48749),
        (126.4, d5, None),  # 5
        (74.683, 1.6, 1.7725),
        (16.003, 5.1, None),
        (-90.012, 1.3, 1.7725),
        (46.922, 0.1, None),
        (28.241, 4.2, 1.80518),  # 10
        (-25.611, 1.0, 1.788),
        (263.756, 1.986, None),
        (-24.969, 1.2, 1.816),
        (-95.756, d14, None),
        (0.0, 0.65, None),  # 15
        (59.475, 3.1, 1.497),
        (-44.257, 0.12, None),
        (41.278, 2.8, 1.48749),
        (-120.388, 1.034, None),
        (-37.111, 1.25, 1.84666),  # 20
        (-109.815, d21, None),
        (24.602, 4.0, 1.48749),
        (-293.704, 4.356, None),
        (77.929, 1.65, 1.7432),
        (32.839, 1.151, None),  # 25
        (59.922, 4.2, 1.52249),
        (-97.299, 0.15, None),
        (41.175, 4.3, 1.53172),
        (-72.73, 1.577, None),
        (-28.826, 1.5, 1.816),  # 30
        (208.761, d31, None),  # 31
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
