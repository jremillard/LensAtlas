"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d26, d30
    1: (1.4667, 8.3049, 46.0314, 39.5925, 3.8441, 38.002246),
    2: (26.7287, 8.3049, 21.9738, 11.1567, 12.4549, 57.827945),
    3: (47.6556, 11.1757, 8.9055, 3.4583, 6.77, 71.212026),
    4: (55.0299, 13.9284, 1.75, 1.6, 3.6349, 76.205709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8.8623, 4.611e-07, -4.1866e-10, 1.2514e-12, -9.731e-16),
    21: (1.877, -3.2424e-06, -1.7925e-09, 1.0193e-12, -4.6187e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (198.2709, 1.5, 1.84666),  # 1
        (89.8483, 1.0, None),
        (88.6175, 10.8, 1.603),
        (-340.0238, 0.1, None),
        (73.7095, 5.2, 1.713),  # 5
        (153.6693, d6, None),
        (277.6968, 1.2, 1.79668),
        (34.1275, 7.4, None),
        (-162.7658, 0.9, 1.7725),
        (38.8612, 5.3, 1.84666),  # 10
        (0.0, d11, None),
        (-46.0766, 1.0, 1.6516),
        (90.6302, 2.8, 1.84666),
        (1186.52, d14, None),
        (0.0, 0.72, None),  # 15
        (-321.4315, 2.25, 1.59318),
        (-98.7415, 0.1, None),
        (61.1386, 9.2, 1.59318),
        (-42.5094, 1.0, 1.834),
        (-296.1661, d20, None),  # 20
        (85.1944, 12.15, 1.713),
        (-112.0244, 2.6, None),
        (66.9878, 12.0, 1.49782),
        (-47.2487, 0.1, None),
        (-116.3858, 6.3, 1.834),  # 25
        (34.2324, d26, None),
        (125.4407, 4.95, 1.70154),
        (-72.224, 3.1, None),
        (-43.6389, 1.0, 1.835),
        (-64.4054, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
