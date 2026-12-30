"""Miniature camera lens, 4 elements, 2.84 mm, f/1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.191, 0.059683, 0.17068, -0.42346, 0.59615, -0.60392, 0.3745, -0.10831),
    2: (-8.6836, -0.21376, 0.44803, -0.73368, 0.64665, -0.29347, 0.045643, -0.00028687),
    3: (-1.5553, -0.54299, 1.3536, -2.7445, 2.9803, -1.811, 0.60041, -0.082037),
    4: (-4.0731, 0.27617, -0.44873, 0.39098, -0.7412, 1.0577, -0.68768, 0.16152),
    5: (-99.0, -0.50225, 1.7339, -3.9157, 5.1997, -4.1865, 1.8853, -0.36852),
    6: (-49.0952, -1.0429, 2.4458, -4.341, 4.9848, -3.4907, 1.3379, -0.2098),
    7: (-5.29, 0.053609, -0.17358, 0.11919, -0.042196, 0.0090643, -0.0011555, 6.2896e-05),
    8: (-0.2187, 0.080191, -0.27357, 0.20542, -0.090242, 0.023192, -0.0031556, 0.00016999),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5026, 0.2871, 1.62),  # 1
    (1.042, 0.1092, None),
    (0.7877, 0.4239, 1.53),
    (1.4859, 0.7277, None),
    (-33.144, 0.3435, 1.53),  # 5
    (1.3931, 0.1703, None),
    (0.6651, 0.8166, 1.53),
    (1.9542, 0.3012, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6106, None),  # 10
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
print(json.dumps(out))
