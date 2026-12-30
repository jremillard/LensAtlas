"""Lithography lens of two fluoride crystals for 157 nm, 5 times smaller, NA 0.845. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.62  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 50.2925  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -5.0711e-08, -2.69841e-12, -2.24825e-16, 1.47901e-20, -7.36141e-24, 5.28193e-28),
    8: (0.0, -1.17125e-07, 2.02206e-12, -6.53846e-17, -2.08968e-21, 1.13e-24, -5.82303e-29),
    23: (0.0, -5.8573e-09, 2.11397e-13, 3.79243e-18, 3.75671e-21, -3.64391e-25, 1.20656e-29),
    30: (0.0, -9.53171e-09, -5.91081e-13, 3.31023e-18, -1.51389e-23, -1.55302e-26, 1.56823e-31),
    34: (0.0, 3.09397e-08, 1.11371e-13, -3.2156e-18, -2.49671e-23, 3.23333e-27, -4.87033e-32),
    49: (0.0, -2.19448e-08, 1.00259e-12, 8.08155e-18, -1.03227e-21, 7.60326e-26, -1.0419e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (357.2634, 26.149, 1.5593067),  # 1
    (-297.0401, 1.0, None),
    (170.9503, 36.7291, 1.5593067),
    (112.6670429746, 16.5962, None),
    (-5984.0982, 15.0578, 1.5593067),  # 5
    (188.4076, 17.0132, None),
    (-252.9808, 15.0, 1.5593067),
    (262.74648905, 30.0542, None),
    (-101.9787, 15.0008, 1.5593067),
    (2235.5421, 7.2133, None),  # 10
    (-888.0078, 43.9491, 1.5593067),
    (-147.4825, 0.8522, None),
    (0.0, 31.3308, 1.5593067),
    (-393.4393, 1.0, None),
    (511.469, 56.8866, 1.5593067),  # 15
    (-479.6698, 2.1082, None),
    (260.0, 52.3298, 1.5593067),
    (-7410.4184, 1.029, None),
    (211.4801, 45.7949, 1.5593067),
    (1920.5993, 38.5835, None),  # 20
    (-577.1751, 15.6991, 1.65669),
    (269.2934, 48.1373, None),
    (-9370.3148425787, 15.697, 1.65669),
    (113.0584, 36.9886, None),
    (-127.5609, 38.262, 1.65669),  # 25
    (1066.9193, 1.0, None),
    (471.2885, 50.4185, 1.5593067),
    (-141.8041, 1.3036, None),
    (-178.9088, 15.0, 1.65669),
    (306.7672863366, 1.6457, None),  # 30
    (351.0282, 56.7679, 1.5593067),
    (-193.2869, 1.0, None),
    (-206.3651, 15.0, 1.65669),
    (2888.0032345636, 7.1378, None),
    (3325.8738, 38.014, 1.5593067),  # 35
    (-322.1797, 1.0, None),
    (504.0637, 55.6561, 1.5593067),
    (-423.6964, 14.0032, None),
    (0.0, 14.7678, None),
    (395.14, 66.9711, 1.5593067),  # 40
    (-365.3907, 5.765, None),
    (-315.6666, 25.4887, 1.5593067),
    (-875.1589, 7.9214, None),
    (465.5962, 40.0, 1.5593067),
    (934.4138, 0.8496, None),  # 45
    (448.1143, 40.0, 1.5593067),
    (12656.813, 1.1935, None),
    (176.8246, 30.8124, 1.5593067),
    (306.0855937754, 26.2792, None),
    (121.3966, 34.7595, 1.5593067),  # 50
    (982.8938, 3.0966, None),
    (39919.3642, 55.7444, 1.5593067),
    (0.0, 10.2171, None),  # 53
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
