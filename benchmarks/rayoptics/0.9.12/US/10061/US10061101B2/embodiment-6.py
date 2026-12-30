"""Wide-angle lens, 6 elements, 0.74 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.2711, -0.088292, 0.0022344, -0.031766, -0.044686, 0.043867),
    3: (0.0, -0.18545, -0.0087216, 0.046941, -0.015637, -8.6189e-05),
    4: (-0.2984, 0.38914, -0.56268, 0.24546, 0.31177, -5.7448e-06),
    5: (-0.1656, 0.22824, -0.50384, 1.0103, -0.04583, 0.0),
    6: (-13.0213, 0.33483, 1.737, -4.0809, 7.1961, 0.0),
    8: (0.2252, -0.059808, -2.3435, 13.801, -33.28, 0.0),
    9: (-0.428, -1.0242, 2.0299, -7.8454, 22.522, 0.0),
    10: (-0.2171, 0.30472, -4.2934, 5.5364, 25.216, 0.0),
    11: (-7.3855, -0.3386, 0.28147, -0.44594, 1.7858, 0.0),
    12: (-6.6397, 0.11666, -0.46817, 0.26234, -0.16935, 5.4105e-05),
    13: (33.1161, 0.33818, -0.85313, 0.54756, -0.18769, 3.6446e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1000.0, 0.4331, 1.544),  # 1
    (0.5451, 0.4623, None),
    (1.4562, 0.3, 1.544),
    (1.0149, 0.0493, None),
    (0.8816, 0.6109, 1.636),  # 5
    (2.2406, 0.1814, None),
    (0.0, 0.03, None),
    (1.1281, 0.7193, 1.544),
    (-0.6332, 0.0404, None),
    (-0.6021, 0.3, 1.636),  # 10
    (-2.9247, 0.0463, None),
    (0.7901, 0.5525, 1.544),
    (6.5636, 0.1, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.4765, None),  # 15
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
