"""Miniature camera lens, 5 elements, 3.74 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.36266, 0.0192062, -0.0750533, 0.151423, -0.298355, 0.0, 0.0, 0.0),
    3: (1.0, -0.0986153, -0.245255, 0.234786, -0.240437, 0.0, 0.0, 0.0),
    4: (-21.6601, -0.13578, -0.0284536, 0.00227791, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 0.000937126, 0.0429392, -0.0315188, 0.0, 0.0, 0.0, 0.0),
    6: (-1.59522, -0.100356, 0.0177829, 0.0704923, 0.00234781, 0.0, 0.0, 0.0),
    7: (0.714848, -0.024407, -0.0190875, 0.0215901, 0.0450515, 0.0, 0.0, 0.0),
    8: (1.0, 0.20309, -0.18947, 0.113542, -0.053648, 0.0113463, 0.0, 0.0),
    9: (-1.70698, 0.0858505, -0.00206838, 0.00337376, -0.0112385, 0.00785393, -0.00271094, 0.00030558),
    10: (-18.48, -0.119138, 0.0603943, -0.0136419, 0.00163544, -0.000101775, 1.97813e-06, 0.0),
    11: (-4.81347, -0.0617602, 0.0231699, -0.00530315, 0.000666135, -3.69324e-05, 3.58619e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (1.74511, 0.611, 1.53),
    (-7.7737, 0.114, None),
    (-3.0753, 0.233, 1.64),
    (-10.929, 0.28, None),  # 5
    (-7.7326, 0.241, 1.53),
    (-18.856, 0.393, None),
    (-2.96227, 0.524, 1.53),
    (-1.42134, 0.162, None),
    (2.6821, 0.836, 1.53),  # 10
    (1.06605, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.337, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
