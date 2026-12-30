"""Miniature camera lens, 5 elements, 3.69 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.8932, 0.21093, -0.30439, 0.32918, -0.31678, 0.20401, -0.099588, 0.02888, 0.0, 0.0),
    2: (-12.3312, 0.082839, -0.24443, 0.21314, -0.23789, 0.18178, -0.054025, 0.0053547, 0.0, 0.0),
    3: (-13.4936, 0.061933, -0.18383, 0.1961, -0.35505, 0.34044, -0.056513, -0.032198, 0.0, 0.0),
    4: (-87.6338, -0.035969, -0.19573, 0.4908, -0.88766, 1.0049, -0.5721, 0.1241, 0.0, 0.0),
    5: (16.2009, -0.049678, -0.035334, 0.0098907, 0.20164, -0.42264, 0.36455, -0.13268, 0.0, 0.0),
    6: (-13.2263, 0.11097, -0.12268, 0.21733, -0.28842, 0.2743, -0.16395, 0.040616, 0.0, 0.0),
    7: (13.3405, 0.087998, -0.19587, 0.046556, 0.40447, -1.0028, 1.1603, -0.74096, 0.24572, -0.032579),
    8: (-99.0, -0.12844, 0.29529, -0.46552, 0.43881, -0.2667, 0.10464, -0.025543, 0.0035186, -0.00020838),
    9: (-6.3124, -0.24041, 0.15186, -0.13115, 0.091713, -0.037603, 0.0090739, -0.001288, 0.00010014, -3.304e-06),
    10: (-1.9965, -0.282, 0.19086, -0.10195, 0.039366, -0.010573, 0.0019464, -0.00023446, 1.6513e-05, -5.1069e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6324, 0.4445, 1.54),  # 1
    (2.1214, 0.2804, None),
    (2.4447, 0.649, 1.54),
    (-8.9697, 0.03, None),
    (4.8581, 0.2675, 1.66),  # 5
    (2.389, 0.5877, None),
    (-24.7135, 0.7409, 1.64),
    (0.0, 0.03, None),
    (1.3012, 0.4565, 1.54),
    (1.0885, 0.4884, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4025, None),  # 12
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
