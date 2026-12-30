"""Wide-angle lens, 5 elements, 2.85 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-19.694, 0.18353, -0.5247, 0.73535, -0.7291, -0.76097, -0.07894),
    3: (-1.0, -0.24292, -0.53665, 0.44554, -0.84312, 0.64492, 0.14822),
    4: (-1.0, -0.1901, -0.73047, 0.069551, -0.31647, 1.4966, -0.30125),
    5: (-1.0, -0.005184, -0.49576, 0.16392, 0.29048, -0.19659, 0.020449),
    6: (-15.997, -0.3365, -0.31143, 0.70364, -0.33789, 0.063316, 0.0),
    7: (-50.0, -0.073805, -0.055897, 0.10189, -0.10439, 0.028358, 0.0),
    8: (1.9123, 0.28059, 0.030451, -0.28081, 0.28123, -0.118, 0.021654),
    9: (-2.9559, -0.23256, 0.20238, -0.11726, 0.092478, 0.0039798, -0.015792),
    10: (-7.4726, -0.062968, -0.01128, 0.008721, -0.00091544, -8.11e-05, 1.3513e-05),
    11: (-4.3674, -0.081288, 0.024765, -0.008173, 0.002019, -0.00030828, 2.0207e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.024, None),  # 1
    (2.2, 0.55, 1.544),
    (-9.882, 0.129, None),
    (-5.9, 0.24, 1.64),
    (-4.792, 0.23, None),  # 5
    (-2.361, 0.25, 1.64),
    (-100.0, 0.14, None),
    (-1.956, 0.625, 1.544),
    (-0.67, 0.064, None),
    (1.465, 0.423, 1.544),  # 10
    (0.613, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.584, None),  # 13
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
