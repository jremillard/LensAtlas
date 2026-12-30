"""Zoom lens, 16 elements, 16.5 to 131.33 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d15, d23, d29
    1: (2.1, 26.73, 4.27, 39.534199),
    2: (33.56, 10.45, 2.19, 62.599991),
    3: (61.06, 3.07, 1.47, 76.279275),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 2.2966e-05, -4.7132e-08, 5.99e-11),
    18: (0.0, -2.1485e-06, 0.0, 0.0),
    26: (0.0, -3.9778e-05, -7.7766e-08, -5.7543e-10),
}  # fmt: skip


def rows(d6, d15, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (139.682, 2.2, 1.84666),  # 1
        (75.992, 0.25, None),
        (78.391, 7.7, 1.497),
        (-4570.944, 0.2, None),
        (62.352, 5.46, 1.7725),  # 5
        (161.088, d6, None),
        (115.906, 0.1, 1.527),
        (67.072, 1.1, 1.83481),
        (12.527, 7.23, None),
        (-34.164, 1.5, 1.83481),  # 10
        (81.139, 0.11, None),
        (34.699, 4.78, 1.84666),
        (-30.34, 0.63, None),
        (-24.084, 2.44, 1.79936),
        (-137.36, d15, None),  # 15
        (19.085, 3.97, 1.487),
        (-54.588, 0.5, None),
        (25.073, 3.26, 1.48755),
        (-27.145, 1.2, 1.83243),
        (121.546, 1.0, None),  # 20
        (-50.404, 1.8, 1.78523),
        (-14.753, 0.9, 1.804),
        (88.783, d23, None),
        (46.867, 4.93, 1.49001),
        (-22.237, 0.5, None),  # 25
        (819.574, 2.3, 1.60547),
        (-40.146, 0.0, None),
        (-40.271, 1.0, 1.84699),
        (-633.719, d29, None),  # 29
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
