"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d31, d33, d39, d43
    1: (7.49, 5.03, 39.19, 0.0301),
    2: (1.63, 8.87, 41.21, 0.0301),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.81391784, -0.00028936816, 0.0001279498, -5.0133951e-06, -5.9866291e-08, 8.8691765e-09, -1.2644848e-10, -6.3247711e-12, 2.0939799e-13, 1.1050401e-15, -1.2697634e-16, 9.3349335e-19, 3.578895e-20, -5.7205263e-22, -3.6266843e-24, 1.2231076e-25, -2.6665566e-28, -9.4411509e-30, 5.8944135e-32),
    2: (0.0179895, 4.1623046e-06, 5.641624e-05, 3.1467105e-07, -1.8118949e-07, 3.3079409e-09, 1.9778842e-10, -5.9651361e-12, -1.2457572e-13, 5.7027521e-15, 2.6695282e-17, -2.9095336e-18, 7.4903683e-21, 8.4961232e-22, -5.90508e-24, -1.2830907e-25, 1.2410587e-27, 8.0813372e-30, -9.348871e-32),
    21: (0.0, -9.0742884e-05, 2.7314424e-05, -7.4319044e-07, -1.6638597e-07, 1.9305555e-08, -5.7250326e-10, -2.7007812e-11, 1.6384585e-12, 3.5607132e-14, -3.3380393e-15, -8.0006335e-18, 3.38904e-18, -1.2245202e-20, -1.9741633e-21, 1.0230275e-23, 6.0239946e-25, -1.9126804e-27, -8.3011777e-29),
    22: (0.0, -1.289731e-05, 1.7124061e-05, 6.053815e-07, -1.3500811e-07, 7.3910737e-09, 6.9100668e-11, -2.4933814e-11, 5.8535011e-13, 3.4810046e-14, -1.477946e-15, -2.3089753e-17, 1.5950454e-18, 6.1963265e-21, -9.0906372e-22, 1.491322e-25, 2.6919663e-25, -2.4535051e-28, -3.2943196e-29),
}  # fmt: skip


def rows(d31, d33, d39, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (-26.9404, 4.5007, 1.53097),  # 1
        (-60.0953, 12.6346, None),
        (100.6651, 1.9991, 1.91082),
        (27.7067, 8.8282, None),
        (52.2511, 1.8779, 1.804),  # 5
        (23.3682, 22.5232, None),
        (-34.903, 3.7499, 1.7888),
        (-31.1911, 5.2433, None),
        (-28.3494, 4.5698, 1.71299),
        (-42.28, 8.1936, None),  # 10
        (-31.9832, 4.5251, 1.62299),
        (-28.9117, 0.4991, None),
        (214.9795, 4.6012, 1.80809),
        (-187.8992, 57.5074, None),
        (72.5312, 12.3648, 1.497),  # 15
        (-117.9602, 18.2286, None),
        (76.0673, 15.2595, 1.60311),
        (-47.5909, 1.4003, 1.84666),
        (40.352, 16.1237, 1.497),
        (-85.0845, 9.6987, None),  # 20
        (-70.7541, 8.0009, 1.51633),
        (-50.0375, 30.8403, None),
        (169.8434, 8.3237, 1.80518),
        (-333.8444, 119.2496, None),
        (271.9779, 12.5631, 1.804),  # 25
        (-122.5999, 14.3419, None),
        (-59.6127, 10.9728, 1.5927),
        (-39102.4957, 16.819, 1.72916),
        (-75.6151, 85.7198, None),
        (-54.586, 1.6986, 1.8061),  # 30
        (-97.4347, d31, None),
        (228.7789, 4.047, 1.60311),
        (-114.9233, d33, None),
        (-61.6554, 0.9991, 1.7888),
        (75.3388, 0.0808, None),  # 35
        (77.9902, 6.666, 1.53775),
        (-84.4693, 0.1991, None),
        (93.0401, 7.0207, 1.497),
        (-86.84, d39, None),
        (78.3184, 6.4841, 1.94595),  # 40
        (0.0, 21.0, None),
        (0.0, 42.8, 1.51633),
        (0.0, d43, None),  # 43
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
