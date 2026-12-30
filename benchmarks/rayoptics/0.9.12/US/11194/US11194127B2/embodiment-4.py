"""Wide-angle lens, 6 elements, 1.64 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.58735, 0.3376, -0.27338, 0.18221, -0.080369, 0.021852, -0.0033044, 0.00021488),
    2: (-89.414, 0.32806, 0.23905, -1.1079, 1.7795, -1.1836, 0.26682, 0.0),
    3: (-11.644, -0.027205, 0.27059, -0.58434, 0.29495, 0.0, 0.0, 0.0),
    4: (-77.102, 0.071257, 0.097925, -0.46462, 0.30882, 0.0, 0.0, 0.0),
    5: (-2.0476, -0.071674, -0.24716, -0.44775, -1.0722, 0.0, 0.0, 0.0),
    6: (-0.23028, 0.075193, -0.72649, 10.747, -61.226, 168.66, -234.21, 128.77),
    7: (-2.7207, -0.63029, 1.3904, -2.0099, -0.72498, 6.8509, -9.3784, 4.2517),
    8: (-2.7421, -0.5321, 1.0719, -1.5641, 1.527, -0.95023, 0.33858, -0.052709),
    9: (2.368, 0.21829, -0.41759, 0.63066, -0.53346, 0.25283, -0.062383, 0.0062531),
    10: (-1.2812, 0.12378, -0.03845, -0.16279, 0.24478, -0.13613, 0.034313, -0.0032779),
    11: (-7.3768, -0.12517, -0.051318, 0.083601, -0.042511, 0.010983, -0.0014244, 7.3473e-05),
    12: (-3.3833, -0.18686, 0.11622, -0.050119, 0.013959, -0.0023947, 0.00022566, -8.8343e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.532, 0.28, 1.545),  # 1
    (5.326, 0.534, None),
    (3.13, 0.266, 1.669),
    (6.139, 0.28, None),
    (9.166, 0.752, 1.544),  # 5
    (-0.898, 0.035, None),
    (3.344, 0.25, 1.669),
    (1.338, 0.435, None),
    (-3.058, 1.091, 1.544),
    (-0.868, 0.03, None),  # 10
    (1.006, 0.34, 1.657),
    (0.566, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.245, None),  # 14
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
