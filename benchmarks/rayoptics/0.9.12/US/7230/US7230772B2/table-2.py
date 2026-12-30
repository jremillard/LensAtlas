"""Zoom lens, 18 elements, 12.30 to 34.50 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.62  # no value depends on it

POSITIONS = {  # d10, d15, d22, d30
    1: (28.26, 2.8, 12.8, 37.891662),
    2: (14.77, 6.17, 9.43, 43.482561),
    3: (2.5, 13.4, 2.2, 60.558656),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -3.5769e-05, -2.8693e-08, -2.3015e-11),
    7: (0.0, 5.9084e-06, 4.154e-08, 1.5062e-10),
    28: (0.0, -2.2019e-05, 8.2729e-10, 1.7784e-10),
}  # fmt: skip


def rows(d10, d15, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (676.746, 2.47, 1.7),  # 1
        (-999.538, 0.2, None),
        (68.073, 2.0, 1.804),
        (17.7, 6.59, None),
        (34.828, 2.2, 1.52538),  # 5
        (17.5, 11.8, None),
        (398.061, 0.2, 1.52972),
        (144.418, 1.5, 1.804),
        (21.015, 4.33, 1.73164),
        (125.867, d10, None),  # 10
        (48.55, 1.2, 1.84666),
        (17.18, 3.33, 1.54314),
        (-50.922, 4.07, None),
        (25.804, 2.99, 1.56644),
        (-48.378, d15, None),  # 15
        (0.0, 0.26, None),
        (-77.703, 2.02, 1.80518),
        (-17.168, 1.1, 1.804),
        (72.013, 0.87, None),
        (-37.718, 1.1, 1.79602),  # 20
        (15.992, 2.87, 1.80518),
        (-281.628, d22, None),
        (36.399, 4.64, 1.497),
        (-22.55, 0.1, None),
        (330.366, 5.42, 1.48749),  # 25
        (-15.07, 1.2, 1.835),
        (76.167, 0.72, None),
        (208.903, 0.1, 1.52972),
        (208.903, 4.29, 1.48749),
        (-21.727, d30, None),  # 30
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
