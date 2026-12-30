"""Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, first example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -6.863416e-08, 4.859334e-13, -2.057195e-17, 3.201639e-22, -2.523114e-27),
    12: (0.0, 8.098932e-09, -9.636806e-13, 1.116154e-16, -3.04377e-21, 1.215573e-25),
    15: (0.0, -4.473097e-08, 1.795891e-12, 3.95655e-16, -2.247059e-20, 1.011706e-24),
    18: (0.0, -1.158699e-07, -2.269592e-12, 1.016917e-15, -2.021504e-19, 7.925535e-23),
    20: (0.0, -5.706916e-08, -5.778211e-12, -6.537264e-16, 1.389772e-19, -6.4697e-24),
    25: (0.0, -1.47455e-08, -3.284497e-13, -1.122133e-17, -1.223126e-21, 5.753652e-27),
    43: (0.0, 3.968249e-08, 7.644498e-13, -5.449285e-18, -1.405063e-22, -4.941869e-26),
    50: (0.0, -3.75705e-08, 2.386569e-12, -1.53706e-16, 1.786545e-21, -1.972665e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, 1.469595),  # 1
    (0.0, 10.488214, None),
    (-3066.58898, 22.49259, 1.569035),
    (-301.851942, 1.579616, None),
    (-373.563065, 10.0, 1.469595),  # 5
    (194.039093, 142.115106, None),
    (-1372.992013, 37.210129, 1.569035),
    (-255.045857, 0.5, None),
    (288.543105, 50.184066, 1.469595),
    (-657.477385, 0.99682, None),  # 10
    (135.554836, 50.182456, 1.469595),
    (682.222453, 0.999227, None),
    (301.157852, 15.567401, 1.569035),
    (424.615272, 8.907724, None),
    (712.903444, 10.0, 1.469595),  # 15
    (77.410124, 35.517374, None),
    (-2404.634835, 10.0, 1.469595),
    (150.108851, 47.428114, None),
    (-77.101931, 10.0, 1.469595),
    (150.030483, 54.102293, None),  # 20
    (-620.724447, 41.257957, 1.441484),
    (-119.247987, 30.680085, None),
    (327.458398, 52.459389, 1.441484),
    (-210.116733, 0.998527, None),
    (-290.186224, 9.998661, 1.469595),  # 25
    (217.560111, 6.993915, None),
    (249.928586, 61.456926, 1.441484),
    (-188.004673, 1.96063, None),
    (-234.192516, 10.0, 1.60659),
    (-677.382127, 0.998509, None),  # 30
    (418.918086, 45.351036, 1.441484),
    (-218.207291, 0.995405, None),
    (-259.625842, 10.0, 1.530196),
    (185.890992, 17.41967, None),
    (0.0, -16.163247, None),  # 35
    (175.480435, 59.683963, 1.441484),
    (-208.385035, 0.997407, None),
    (-233.843658, 10.0, 1.530196),
    (317.971368, 0.996606, None),
    (170.659301, 54.393032, 1.441484),  # 40
    (-418.731762, 14.011575, None),
    (-231.859939, 10.0, 1.469595),
    (370.085048, 0.996483, None),
    (190.682107, 49.052845, 1.441484),
    (-584.264051, 10.964524, None),  # 45
    (209.648222, 41.386413, 1.441484),
    (-580.650786, 0.998806, None),
    (197.357516, 26.186853, 1.569035),
    (1806.964362, 14.549356, None),
    (-346.593645, 10.0, 1.469595),  # 50
    (78.931585, 1.99154, None),
    (78.728491, 34.825467, 1.569035),
    (607.396108, 7.140922, None),
    (-2059.513172, 59.658346, 1.469595),
    (-720.426837, 1.99801, None),  # 55
    (0.0, 5.0, 1.469595),
    (0.0, 12.000001, None),  # 57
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
out["bf"] = focus(lens)
print(json.dumps(out))
