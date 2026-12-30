"""Lithography lens for the mercury i line, NA 0.75, 4 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 9.37042284e-09, -1.34042308e-11, -2.93763572e-16, 4.67776977e-20, -3.20938884e-24, 6.45491231e-28),
    6: (0.0, 1.89997373e-07, 5.44778562e-12, 4.54051764e-16, -1.82924121e-20, 1.16522467e-23, -2.06950311e-27),
    11: (0.0, -6.63292769e-08, 0.0, 8.79403482e-17, -2.95855443e-20, 3.73744864e-24, -3.39583572e-28),
    21: (0.0, 4.06377005e-08, -1.49057229e-12, 7.25253894e-17, -5.17120726e-21, 3.0566824e-25, -8.62404836e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.75, 0.999982),  # 1
    (282.192219894, 27.457052176, 1.50393369),
    (-241.38121517, 1.13694939, 0.999982),
    (405.519556468, 28.572155428, 1.50393369),
    (-162.327564008, 8.858286438, 0.999982),  # 5
    (-179.515682, 7.0, 1.50393369),
    (118.671268436, 26.564134389, 0.999982),
    (-134.683121024, 7.0, 1.50393369),
    (148.266383499, 28.70206113, 0.999982),
    (-174.097992291, 7.0, 1.50393369),  # 10
    (485.623450869, 14.345038406, 0.999982),
    (-687.547260677, 23.501456012, 1.50393369),
    (-174.368626089, 0.75, 0.999982),
    (5893.679253667, 36.091386395, 1.50393369),
    (-205.521224318, 0.75, 0.999982),  # 15
    (568.218064064, 38.110079014, 1.50393369),
    (-354.923718901, 0.75, 0.999982),
    (280.594221879, 37.712148355, 1.50393369),
    (-1057.381915182, 0.75, 0.999982),
    (147.033621246, 46.010425948, 1.50393369),  # 20
    (-11345.940350233, 0.75, 0.999982),
    (200.357918671, 12.478706933, 1.50393369),
    (97.768502374, 33.133326081, 0.999982),
    (-701.580361435, 7.0, 1.57916392),
    (144.978610318, 26.14703719, 0.999982),  # 25
    (-181.559790041, 7.0, 1.57916392),
    (266.979189364, 30.790963476, 0.999982),
    (-101.856287378, 7.0, 1.57916392),
    (-762.628295888, 3.854117064, 0.999982),
    (-416.729125431, 7.0, 1.50393369),  # 30
    (574.980608014, 8.088102241, 0.999982),
    (-3312.164163035, 34.055164886, 1.50393369),
    (-160.925893173, 0.75, 0.999982),
    (-2523.893889452, 29.749231922, 1.50393369),
    (-236.956196188, 0.75, 0.999982),  # 35
    (1275.048030565, 48.695032094, 1.50393369),
    (-201.292310046, 0.75, 0.999982),
    (-212.25599397, 12.0, 1.61906768),
    (-415.796881796, 12.6, 0.999982),
    (0.0, -5.0, 0.999982),  # 40
    (600.920761675, 32.924992407, 1.50393369),
    (-631.51398014, 0.75, 0.999982),
    (336.754523305, 56.047480672, 1.50393369),
    (-333.20155928, 0.75, 0.999982),
    (-338.496328889, 12.0, 1.61906768),  # 45
    (2065.431059856, 0.75, 0.999982),
    (442.741290839, 10.0, 1.61906768),
    (166.804899968, 3.042467082, 0.999982),
    (171.848735171, 59.085369437, 1.50393369),
    (-933.935513869, 0.75, 0.999982),  # 50
    (169.262017611, 29.393250487, 1.50393369),
    (493.337795039, 0.75, 0.999982),
    (115.491172564, 40.249706496, 1.50393369),
    (983.978746971, 4.288688991, 0.999982),
    (0.0, 44.815189458, 1.50393369),  # 55
    (0.0, 3.0, 0.999982),
    (0.0, 40.0, 1.50393369),
    (0.0, 10.0, 0.999982),  # 58
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
