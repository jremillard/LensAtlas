"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 63.749746  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    19: (0.0, 8.94266e-09, 4.74065e-13, 1.52423e-17, 3.02088e-22, 2.57776e-26, -1.00658e-31),
    33: (0.316202, 4.72957e-09, 2.40757e-12, -2.15896e-17, 2.17268e-21, -7.36783e-26, 3.36149e-30),
    36: (0.0, -1.55031e-08, 6.22128e-13, -2.59658e-17, 9.43107e-22, -2.88354e-26, 3.60267e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-396.81755, 15.164101, 1.560326),  # 1
    (318.45576, 29.207879, None),
    (732.28117, 25.666287, 1.560326),
    (-379.10485, 1.0, None),
    (525.04598, 29.799021, 1.560326),  # 5
    (-386.12241, 1.0, None),
    (296.71481, 27.521447, 1.560326),
    (-1834.92841, 1.0, None),
    (178.21689, 15.0, 1.560326),
    (128.82838, 30.50721, None),  # 10
    (-912.34305, 18.141324, 1.560326),
    (-290.65675, 1.0, None),
    (2184.51382, 47.40547, 1.560326),
    (188.39849, 24.667168, None),
    (-180.63293, 15.0, 1.560326),  # 15
    (308.32087, 19.189943, None),
    (-233.12081, 15.0, 1.560326),
    (439.39083, 32.120556, None),
    (-336.14512, 15.0, 1.560326),
    (-2278.87871, 10.459773, None),  # 20
    (-456.23451, 24.690274, 1.560326),
    (-254.53495, 1.0, None),
    (2814.34795, 54.862219, 1.560326),
    (-244.85996, 1.0, None),
    (-1839.77632, 33.926267, 1.560326),  # 25
    (-387.77935, 1.0, None),
    (350.0, 44.271958, 1.501455),
    (22107.52832, 1.0, None),
    (254.93631, 55.237937, 1.560326),
    (-6319.95498, 31.357005, None),  # 30
    (664.06027, 18.849345, 1.560326),
    (185.98655, 69.207456, None),
    (-174.3416, 15.0, 1.560326),
    (227.17956, 38.807665, None),
    (-241.621, 15.0, 1.560326),  # 35
    (4079.61757, 15.799849, None),
    (-376.03072, 39.9646, 1.501455),
    (-218.60371, 1.0, None),
    (0.0, 6.289754, None),
    (1034.55937, 49.970241, 1.501455),  # 40
    (-321.64602, 1.0, None),
    (468.84931, 48.186456, 1.501455),
    (-704.77302, 17.319103, None),
    (-346.54415, 25.0, 1.560326),
    (-611.18135, 5.972669, None),  # 45
    (506.91799, 50.0, 1.560326),
    (-1493.04288, 6.590003, None),
    (277.37401, 50.0, 1.501455),
    (1289.1136, 7.965482, None),
    (179.54228, 44.409645, 1.501455),  # 50
    (446.48076, 1.057673, None),
    (182.12642, 32.279024, 1.501455),
    (558.39361, 8.108756, None),
    (-10831.21505, 50.0, 1.560326),
    (322.39407, 2.037539, None),  # 55
    (399.72415, 50.0, 1.560326),
    (-1901.87993, 13.389654, None),  # 57
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
