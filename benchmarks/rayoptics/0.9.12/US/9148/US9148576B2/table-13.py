"""Zoom lens, 17 elements, 10.31 to 100.6 mm, f/3.657 to 5.799. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d6, d15, d22, d26, d30
    1: (0.931, 19.0512, 1.9788, 7.0763, 0.0),
    2: (19.959, 4.6009, 3.7822, 5.2729, 13.7884),
    3: (33.2042, 1.623, 0.512, 8.5431, 20.145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.8115e-06, -3.53409e-07, 2.30973e-09, -1.22024e-11),
    17: (0.0, -0.00012866, 1.17974e-06, -4.72888e-08, -2.76128e-09),
    18: (0.0, 0.000439407, 1.3355e-06, -1.82741e-07, 0.0),
    26: (0.0, -2.01216e-05, -1.1369e-06, 1.04261e-07, -2.22909e-09),
}  # fmt: skip


def rows(d6, d15, d22, d26, d30):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (64.9819, 1.3, 1.90366),  # 1
        (36.3975, 0.01, 1.56732),
        (36.3975, 6.66, 1.497),
        (-1186.1757, 0.2, None),
        (34.2934, 4.2232, 1.618),  # 5
        (162.5347, d6, None),
        (33.6698, 0.2, 1.5146),
        (36.8067, 0.8, 1.91082),
        (8.1262, 4.0531, None),
        (-29.8667, 0.65, 1.91082),  # 10
        (20.0064, 0.4, None),
        (15.8824, 2.9802, 1.92286),
        (-31.7119, 0.7663, None),
        (-16.6818, 0.6, 1.7725),
        (-54.0405, d15, None),  # 15
        (0.0, 1.2, None),
        (9.0025, 3.233, 1.58313),
        (-17.0238, 0.46, None),
        (-52.233, 0.5, 1.90366),
        (12.6447, 1.5345, None),  # 20
        (46.2818, 2.9182, 1.59282),
        (-9.5695, d22, None),
        (100.3805, 1.2, 1.80518),
        (-28.6956, 0.01, 1.56732),
        (-28.6956, 0.6, 1.80139),  # 25
        (19.702, d26, None),
        (-10.7494, 0.63, 1.80518),
        (-17.3803, 0.2, None),
        (-4854.1028, 2.1691, 1.48749),
        (-20.5041, d30, None),  # 30
        (0.0, 9.8, None),
        (0.0, 2.8, 1.5168),
        (0.0, 1.0, None),  # 33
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
