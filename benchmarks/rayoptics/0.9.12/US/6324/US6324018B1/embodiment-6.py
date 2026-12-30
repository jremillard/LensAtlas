"""Zoom lens, 16 elements, 28.959 to 241.776 mm, f/4.479 to 7.093. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 20.207, 12.238, 37.779),
    2: (21.012, 9.471, 4.11, 66.629),
    3: (36.439, 1.3, 0.9, 104.661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.3922e-06, 4.1434e-09, -4.2437e-10, 5.6556e-12, -2.9269e-14),
    22: (0.0, 5.208e-06, 9.8832e-09, 4.5549e-11, -7.6302e-14, 0.0),
    30: (0.0, -2.053e-05, -4.2126e-08, -1.3722e-11, -8.1119e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (95.886, 2.8, 1.84666),  # 1
        (57.114, 8.5, 1.48749),
        (-282.556, 0.1, None),
        (41.197, 5.15, 1.48749),
        (122.275, d5, None),  # 5
        (76.472, 1.6, 1.7725),
        (15.849, 5.1, None),
        (-97.348, 1.3, 1.7725),
        (45.089, 0.1, None),
        (27.73, 4.2, 1.80518),  # 10
        (-26.009, 1.0, 1.788),
        (492.13, 1.964, None),
        (-24.105, 1.2, 1.816),
        (-96.507, d14, None),
        (0.0, 0.65, None),  # 15
        (64.916, 3.1, 1.497),
        (-42.644, 0.12, None),
        (41.43, 2.8, 1.48749),
        (-108.176, 0.998, None),
        (-36.866, 1.25, 1.84666),  # 20
        (-108.275, d21, None),
        (24.609, 4.0, 1.48749),
        (-311.343, 4.365, None),
        (77.869, 1.65, 1.7432),
        (32.885, 1.142, None),  # 25
        (59.513, 4.2, 1.52249),
        (-100.728, 0.15, None),
        (41.688, 4.3, 1.53172),
        (-69.997, 1.581, None),
        (-28.86, 1.5, 1.816),  # 30
        (203.327, d31, None),  # 31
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
