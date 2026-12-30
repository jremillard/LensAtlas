"""Wide-angle lens, 4 elements, 0.74 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.0866, -0.015939, 0.013334, -0.0073368, 0.0015827, 0.0, 0.0, 0.0),
    2: (0.88882, -0.30738, 0.13359, 0.78721, -1.5876, -0.32235, 3.2946, -3.0956),
    3: (-2.1991, -0.17926, 1.8236, -10.315, 14.305, 0.0, 0.0, 0.0),
    4: (-80.022, -2.0696, 10.438, -39.43, 45.976, 0.0, 0.0, 0.0),
    6: (-2.005, -0.39002, -13.809, 323.41, -5218.2, 46528.0, -208330.0, 364920.0),
    7: (-0.62863, -1.031, -2.1711, -33.906, 487.27, -2157.0, 4420.2, -3667.6),
    8: (-1.2355, -0.7911, 13.846, -101.65, 508.53, -1358.7, 1729.4, -836.94),
    9: (-3.3466, -2.2144, 14.151, -30.438, 27.071, 13.448, -56.235, 39.481),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.359, 0.3, 1.613),  # 1
    (1.114, 0.725, None),
    (-2.18, 0.74, 1.64),
    (-1.536, 0.17, None),
    (0.0, 0.22, None),  # 5
    (1.198, 0.847, 1.535),
    (-0.645, 0.111, None),
    (-0.337, 0.471, 1.634),
    (-0.446, 0.1, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.672, None),  # 11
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
print(json.dumps(out))
