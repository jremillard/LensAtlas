"""Wide-angle lens, 5 elements, 1.37 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.993, 0.12251, -0.060422, -0.0037085, 0.046146, -0.027574, 0.0064816, 0.0),
    2: (-15.423, 0.21088, -0.4321, 0.8455, -1.0589, 0.80556, -0.2428, 0.0),
    3: (-7.64, 0.73291, -8.5315, 49.375, -153.35, 187.03, 1.8078e-06, 0.0),
    4: (-20.0, -0.97557, 3.5653, -47.098, 219.23, 197.27, -1.8065e-08, 0.0),
    6: (-1.0, -1.52, 3.8401, -126.02, 980.45, -3321.1, 5741.1, 0.0),
    7: (-7.2804, -4.3029, 19.927, -75.031, 143.58, -114.3, -8.3588, 0.0),
    8: (-3.1047, -4.447, 38.595, -160.27, 368.89, -426.61, 162.91, 0.0),
    9: (-0.47538, -1.2734, 14.567, -45.553, 80.284, -77.21, 31.055, 0.0),
    10: (-6.3024, 0.017484, -0.93319, 2.241, -3.1247, 2.461, -0.99628, 0.16291),
    11: (-0.62583, -0.39906, -0.52273, 1.7233, -2.3485, 1.7007, -0.65048, 0.10333),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.814, 0.402, 1.544),  # 1
    (-1.199, 0.174, None),
    (-2.494, 0.354, 1.544),
    (-2.89, -0.008, None),
    (0.0, 0.074, None),  # 5
    (-38.715, 0.626, 1.535),
    (-0.553, 0.233, None),
    (-0.279, 0.206, 1.64),
    (-0.775, 0.072, None),
    (0.459, 0.406, 1.535),  # 10
    (0.995, 0.4, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.252, None),  # 13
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
