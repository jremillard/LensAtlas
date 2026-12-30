"""Miniature camera lens, 6 elements, 4.74 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.086729, 0.0016725, 0.00219, -0.0032743, -0.0015989, 0.0028519, -0.0017944, 0.0),
    2: (3.0, -0.056043, 0.05337, -0.031864, 0.0061535, 0.00025376, -0.00035538, 0.0),
    4: (-15.49, -0.1019, 0.086736, -0.020543, -0.019651, 0.02382, -0.0072111, 0.0),
    5: (-6.3207, -0.0073839, 0.014285, 0.020993, -0.025055, 0.0147, -0.00027394, 0.0),
    6: (3.0, -0.0078835, -0.043196, 0.03241, -0.052262, 0.029588, 0.0, 0.0),
    7: (3.0, -0.050116, 0.00043814, -0.0096348, -0.0045452, 0.0069418, 0.0, 0.0),
    8: (-3.6054, -0.071792, -0.0095484, -0.0029556, -0.0018234, 0.0020584, 0.0021996, -0.0010954),
    9: (-1.0, -0.021818, -0.023499, 0.0052323, 0.0028101, -0.00083953, -5.5393e-05, 0.0),
    10: (-8.2723, -0.0199, -0.00036439, 0.013355, -0.0047593, 3.5695e-05, 0.00011733, -6.4194e-06),
    11: (-0.73546, 0.036913, -0.016036, 0.0067622, 0.0012158, -0.00026598, -0.00013702, 2.4006e-05),
    12: (-14.063, -0.070662, 0.026141, -0.01121, 0.0037714, -0.00070303, 6.6227e-05, -2.5166e-06),
    13: (-5.4606, -0.035878, 0.0098724, -0.0025913, 0.00045718, -5.1376e-05, 3.3528e-06, -9.5884e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.956, 0.701, 1.544),  # 1
    (19.528, 0.045, None),
    (0.0, 0.032, None),
    (5.172, 0.24, 1.64),
    (2.397, 0.398, None),  # 5
    (30.67, 0.365, 1.544),
    (41.726, 0.235, None),
    (3.016, 0.315, 1.544),
    (3.889, 0.555, None),
    (-1.411, 0.393, 1.544),  # 10
    (-1.523, 0.05, None),
    (2.188, 1.142, 1.535),
    (1.834, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.625, None),  # 15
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
