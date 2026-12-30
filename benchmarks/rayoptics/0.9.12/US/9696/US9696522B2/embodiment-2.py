"""Wide-angle lens, 5 elements, 1.23 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (8.8818, 0.024637, -0.0050123, 0.00071385, -7.0362e-05, 4.3423e-06, -1.2856e-07, 0.0),
    4: (-0.77009, 0.02364, -0.003216, 0.00033096, -0.00015612, 1.2008e-05, 2.2566e-07, 0.0),
    5: (2.0517, 0.0013783, 0.00089419, -0.00015171, -3.4552e-05, 4.3874e-06, -1.3839e-08, -2.0729e-10),
    6: (-1.0, 0.010858, -0.001276, -0.00034873, 0.00014926, 3.4399e-06, -4.3707e-16, -8.0618e-18),
    8: (-21.054, 0.09661, -0.061612, -0.11153, 0.30044, -0.25518, 0.07588, 0.0),
    9: (-0.86216, 0.94525, -1.1323, 0.84846, -0.33252, 0.08486, -0.0086098, 0.0),
    10: (-1.9123, 0.30429, -0.59312, 0.44429, -0.11627, 0.0094345, 0.0, 0.0),
    11: (-0.59991, 0.087235, -0.024183, 0.015537, -0.0028897, 5.5555e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.115, 0.85, 1.788),  # 1
    (3.331, 1.552, None),
    (14.859, 0.75, 1.544),
    (1.998, 1.027, None),
    (4.97, 2.226, 2.002),  # 5
    (56.338, 1.674, None),
    (0.0, 0.275, None),
    (2.65, 1.372, 1.544),
    (-0.595, 0.07, None),
    (-0.547, 1.081, 1.639),  # 10
    (-1.437, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.6, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.087, None),  # 15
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
print(json.dumps(out))
