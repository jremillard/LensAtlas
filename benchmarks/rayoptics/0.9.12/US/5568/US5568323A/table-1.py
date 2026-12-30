"""Zoom lens, 15 elements, 29 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d27
    1: (47.73, 1.1, 15.16, 39.717682),
    2: (13.37, 12.31, 8.1, 46.775062),
    3: (1.53, 21.79, 2.66, 52.230239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.9966e-06, -4.1814e-09, 2.9596e-12, -7.5317e-15),
    8: (0.0, -2.9949e-06, -6.8772e-10, 8.227e-13, -2.0241e-15),
}  # fmt: skip


def rows(d7, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (201.329, 2.08, 1.7859),  # 1
        (33.552, 0.13, 1.5201),
        (29.66, 10.78, None),
        (-168.59, 2.0, 1.7725),
        (84.817, 0.2, None),  # 5
        (64.136, 5.87, 1.84666),
        (-1170.0, d7, None),
        (40.9, 0.1, 1.5201),
        (40.9, 6.8, 1.48749),
        (-263.618, 3.73, None),  # 10
        (100.246, 1.7, 1.80518),
        (32.457, 6.5, 1.48749),
        (617.603, 0.1, None),
        (51.821, 5.18, 1.6968),
        (-305.0, d15, None),  # 15
        (0.0, 1.51, None),
        (-3666.343, 3.5, 1.80518),
        (-41.45, 1.5, 1.53172),
        (41.45, 3.6, None),
        (-32.725, 1.8, 1.53172),  # 20
        (-146.696, d21, None),
        (4545.063, 4.44, 1.5924),
        (-30.134, 0.1, None),
        (111.252, 3.9, 1.5924),
        (-74.0, 2.18, None),  # 25
        (-28.7, 1.6, 1.7552),
        (-90.1, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
