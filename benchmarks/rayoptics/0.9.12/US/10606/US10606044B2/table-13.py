"""Zoom lens, 20 elements, 24.7626 to 67.8916 mm, f/2.9207 to 2.9224. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d32
    1: (2.7009, 14.4813, 8.097, 35.0),
    2: (14.7764, 5.1983, 2.5443, 48.7335),
    3: (32.2706, 0.5017, 0.5, 59.0745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.17659e-05, -1.71813e-08, 9.92318e-11, -3.11252e-13, 5.02644e-16),
    14: (0.0, -1.47671e-06, -1.57141e-08, 8.36707e-11, -3.05218e-13, 0.0),
    30: (0.0, -1.83853e-05, -2.66019e-08, 7.48453e-11, -4.73022e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (135.7175, 0.8, 1.92286),  # 1
        (84.5917, 5.0219, 1.61997),
        (203.8066, 0.2, None),
        (57.9825, 6.8816, 1.6968),
        (167.422, d5, None),  # 5
        (121.5119, 0.3, 1.5146),
        (73.887, 1.0, 1.72916),
        (16.5921, 8.2341, None),
        (-49.4155, 0.9792, 1.83481),
        (21.8307, 6.5169, 2.001),  # 10
        (-89.8329, 3.8827, None),
        (-20.4352, 0.8, 1.72916),
        (-35.227, 0.2, 1.5146),
        (-35.227, d14, None),
        (0.0, 1.0, None),  # 15
        (53.0947, 0.8, 1.92286),
        (30.7289, 10.1458, 1.497),
        (-19.1143, 0.8, 1.7725),
        (-95.5054, 0.2, None),
        (192.2312, 3.4715, 1.92286),  # 20
        (-82.3958, d21, None),
        (36.6584, 7.4797, 1.61997),
        (-81.9954, 1.9809, None),
        (-191.228, 4.7303, 1.497),
        (-35.9632, 0.8, 1.92119),  # 25
        (-69.0006, 0.2, None),
        (30.1487, 0.8, 1.83481),
        (16.5401, 6.0585, 1.497),
        (39.5339, 5.1704, None),
        (-153.1941, 0.2, 1.5146),  # 30
        (-84.6842, 1.0, 1.48749),
        (-120.4974, d32, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 34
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
