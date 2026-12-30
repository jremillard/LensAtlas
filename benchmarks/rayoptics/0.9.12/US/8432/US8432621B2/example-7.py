"""Zoom lens, 15 elements, 14.147 to 146.840 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 3.043, 12.008, 6.5483, 4.91, 12.721),
    2: (20.94, 2.838, 6.952, 0.9003, 2.17, 34.497),
    3: (43.909, 6.014, 1.158, 0.7993, 1.495, 45.733),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2961.503, 1.91792e-05, -1.74334e-07, 6.55379e-10, 0.0),
    8: (-0.649, 4.22418e-05, 2.38759e-08, -9.65725e-10, 0.0),
    13: (0.0, 3.86819e-06, 0.0, 0.0, 0.0),
    17: (-1.97, 2.34813e-06, -4.57924e-07, 7.39018e-09, -1.98059e-10),
    18: (18.912, -3.68821e-08, -4.27789e-07, 6.5577e-09, -1.88865e-10),
    22: (1.969, 8.24441e-06, 3.19108e-07, 7.28388e-10, -1.45104e-12),
    23: (-0.59, 9.73179e-05, 5.50685e-07, 1.25607e-09, 5.00731e-11),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (73.5901, 2.1, 1.8),  # 1
        (41.6355, 0.3, None),
        (41.3881, 6.2057, 1.497),
        (356.5805, 0.15, None),
        (49.2645, 5.0812, 1.618),  # 5
        (291.2036, d6, None),
        (-649.7285, 1.2, 1.8061),
        (13.6906, 5.49, None),
        (-37.1757, 0.9, 1.8061),
        (51.154, 0.15, None),  # 10
        (24.9634, 3.5401, 1.80518),
        (-33.1285, d12, None),
        (-17.6831, 1.5574, 1.68893),
        (-10.5246, 0.8337, 1.72916),
        (-1295.2616, d15, None),  # 15
        (0.0, d16, None),
        (24.4495, 2.4628, 1.58913),
        (-373.958, 0.15, None),
        (29.8785, 3.516, 1.618),
        (-23.5453, 0.9, 1.90366),  # 20
        (451.3541, d21, None),
        (23.9802, 9.2575, 1.497),
        (-26.5373, 5.38, None),
        (-34.6912, 4.3773, 1.53172),
        (-15.5255, 1.2, 1.883),  # 25
        (-355.9891, 2.398, 1.69895),
        (-75.7553, d27, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.745, None),  # 29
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
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
