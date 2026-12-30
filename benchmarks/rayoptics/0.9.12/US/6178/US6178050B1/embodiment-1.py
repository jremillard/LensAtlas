"""Zoom lens, 11 elements, 45.946 to 77.2 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d15, d21
    1: (1e10, 9.21, 1.2, 12.65, 19.96),
    2: (1e10, 9.21, 1.2, 8.56, 30.8),
    3: (1e10, 9.21, 1.2, 2.03, 59.47),
    4: (2360.2, 8.79, 1.62, 12.65, 19.96),
    5: (2353.5, 8.79, 1.62, 8.56, 30.8),
    6: (2331.3, 8.79, 1.62, 2.03, 59.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.191e-09, -1.025e-08, 9.042e-11),
    14: (0.0, 1.497e-05, 5.57e-08, -1.486e-10),
    16: (0.0, -7.854e-07, 4.876e-09, -1.834e-12),
}  # fmt: skip


def rows(d8, d14, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (83.338, 2.0, 1.70806),  # 1
        (19.136, 5.48, None),
        (268.777, 2.6, 1.49),
        (-230.525, 0.42, None),
        (50.393, 3.2, 1.61969),  # 5
        (103.402, 5.37, None),
        (19.412, 3.2, 1.67243),
        (25.22, d8, None),
        (27.989, 3.64, 1.51639),
        (-31.18, 1.4, 1.80518),  # 10
        (492.794, 2.12, None),
        (-390.209, 1.2, 1.741),
        (38.197, 2.88, 1.7427),
        (-31.694, d14, None),
        (0.0, d15, None),  # 15
        (-98.72, 3.7, 1.60025),
        (-25.068, 0.97, None),
        (-41.182, 1.6, 1.7784),
        (-106.824, 5.0, None),
        (-18.604, 2.0, 1.77874),  # 20
        (-88.731, d21, None),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
