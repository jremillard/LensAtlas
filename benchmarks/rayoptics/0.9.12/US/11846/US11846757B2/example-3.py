"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0843, -0.00069, 0.001092, -0.00334, 0.003697, -0.0019, 0.0, 0.0),
    3: (-55.3321, -0.04452, 0.19125, -0.22467, 0.1192, -0.02425, 0.0, 0.0),
    4: (99.0, -0.07597, 0.30284, -0.3438, 0.18971, -0.04101, 0.0, 0.0),
    5: (0.702, -0.0196, 0.2265, -0.23564, 0.23608, -0.11041, 0.0, 0.0),
    6: (11.1018, 0.035518, 0.10623, 0.073083, -0.03429, 0.020502, 0.0, 0.0),
    7: (-1.9877, 0.042271, -0.04645, 0.49789, -0.70055, 0.56414, 0.0, 0.0),
    8: (99.0, -0.12636, -0.54103, 0.35651, 0.23563, -0.3343, 0.0, 0.0),
    9: (60.6271, 0.23925, -0.95874, 1.0848, -0.57816, 0.12128, 0.0, 0.0),
    10: (97.1, 0.17629, -0.23315, 0.2221, -0.10567, 0.018185, 0.0, 0.0),
    11: (-99.0, -0.07437, 0.11135, -0.01604, -0.01427, 0.003532, 0.0, 0.0),
    12: (-63.4877, -0.2432, 0.21512, -0.18506, 0.10085, -0.02945, 0.004356, -0.00025937),
    13: (99.0, -0.18846, 0.13558, -0.09013, 0.035636, -0.00769, 0.000793, -2.4734e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6137, None),  # 1
    (1.5504, 0.9594, 1.55),
    (-20.3115, 0.05, None),
    (50.0808, 0.23, 1.67),
    (3.6527, 0.3197, None),  # 5
    (4.8327, 0.2425, 1.55),
    (2.5661, 0.4585, None),
    (31.374, 0.23, 1.55),
    (12.2752, 0.0734, None),
    (-18.7314, 0.2775, 1.65),  # 10
    (-20.0, 1.2035, None),
    (-4.2363, 0.5955, 1.55),
    (500.0, 0.2612, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3988, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
