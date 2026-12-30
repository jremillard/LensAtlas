"""Zoom lens, 13 elements, 5.13 to 99.93 mm, f/2.87 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d23, d25, d29
    1: (0.7, 26.37, 7.79, 4.48, 6.5, 1.001499),
    2: (21.82, 8.79, 3.75, 3.06, 13.81, 0.996825),
    3: (41.22, 1.95, 1.1, 29.25, 4.37, 0.990761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.049432, -9.60062e-05, 2.70978e-07, -6.8618e-08, 2.12024e-09),
    24: (-1.85504, 2.44173e-05, 3.02251e-07, -3.36277e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d23, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (76.193, 1.8, 1.8061),  # 1
        (37.01, 6.3, 1.497),
        (-702.777, 0.2, None),
        (35.961, 4.25, 1.60311),
        (156.906, d5, None),  # 5
        (50.721, 1.0, 1.883),
        (10.92, 2.1, None),
        (35.606, 0.8, 1.883),
        (9.387, 3.6, None),
        (-36.86, 0.7, 1.8061),  # 10
        (52.442, 0.2, None),
        (18.975, 2.4, 1.92286),
        (-151.791, d13, None),
        (0.0, d14, None),
        (11.623, 3.2, 1.58313),  # 15
        (-83.577, 4.3, None),
        (25.898, 0.8, 1.92286),
        (10.684, 0.5, None),
        (26.374, 2.0, 1.7725),
        (-33.636, 0.4, None),  # 20
        (131.126, 0.7, 1.60311),
        (33.819, 0.3, None),
        (0.0, d23, None),
        (20.173, 2.0, 1.58313),
        (143.976, d25, None),  # 25
        (-44.207, 1.8, 1.51633),
        (-25.803, 1.51, None),
        (0.0, 1.0, 1.51633),
        (0.0, d29, None),  # 29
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
