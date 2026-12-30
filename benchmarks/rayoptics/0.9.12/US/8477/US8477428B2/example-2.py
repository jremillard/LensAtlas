"""Zoom lens, 21 elements, 2.5 to 29.26 mm, f/1.65 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.13  # no value depends on it

POSITIONS = {  # d8, d15, d23, d24, d32, d42
    1: (15.73, 0.68, 28.02, 10.89, 6.99, 4.2),
    2: (20.44, 18.01, 8.71, 8.15, 3.23, 7.96),
    3: (20.08, 30.24, 2.25, 2.75, 6.99, 4.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    29: (-0.604805, -1.63984e-05, 2.26542e-09, 1.27939e-11),
}  # fmt: skip


def rows(d8, d15, d23, d24, d32, d42):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (64.751, 2.49, 1.90366),  # 1
        (35.669, 12.52, None),
        (90.978, 5.03, 1.92286),
        (414.15, 0.99, None),
        (76.842, 1.49, 1.90366),  # 5
        (30.252, 5.9, None),
        (73.53, 1.5, 1.90366),
        (38.28, d8, None),
        (59.61, 5.88, 1.713),
        (-80.277, 0.2, None),  # 10
        (52.807, 1.49, 1.90366),
        (24.666, 6.29, 1.497),
        (-800.047, 0.2, None),
        (46.681, 3.49, 1.6968),
        (-214.965, d15, None),  # 15
        (73.578, 1.0, 1.883),
        (8.634, 3.88, None),
        (-30.101, 0.8, 1.883),
        (30.433, 0.66, None),
        (463.445, 0.8, 1.804),  # 20
        (101.183, 0.41, None),
        (22.738, 1.98, 1.92286),
        (-154.007, d23, None),
        (0.0, d24, None),
        (20.059, 2.25, 1.92286),  # 25
        (-83.065, 0.69, None),
        (-27.269, 0.9, 2.0033),
        (23.483, 5.0, None),
        (21.413, 3.66, 1.68893),
        (-25.098, 0.69, None),  # 30
        (98.893, 0.89, 2.00069),
        (18.933, d32, None),
        (19.559, 3.49, 1.497),
        (-34.809, 0.49, None),
        (40.104, 1.54, 1.48749),  # 35
        (-158.877, 0.69, None),
        (-30.448, 0.8, 2.00069),
        (23.916, 0.9, None),
        (121.514, 2.09, 1.65844),
        (-26.189, 0.49, None),  # 40
        (19.895, 3.15, 1.60311),
        (-49.272, d42, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.85, 1.51633),
        (0.0, 1.0, None),  # 45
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
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
print(json.dumps(out))
