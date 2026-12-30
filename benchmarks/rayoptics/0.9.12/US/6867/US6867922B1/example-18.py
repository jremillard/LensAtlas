"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 74.305  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -6.151422e-08, 2.635679e-12, -4.629311e-17, 1.256802e-22, -5.255483e-25, 8.024017e-29),
    5: (402.2539, 3.238513e-08, 1.444575e-12, -1.299191e-17, -2.782533e-21, 1.258182e-26, 1.215906e-30),
    10: (0.0, 9.060021e-08, 6.368879e-11, 1.867166e-15, 9.142776e-20, 8.772362e-23, -1.631989e-26),
    12: (0.0, 2.327945e-07, -8.622504e-11, 7.848182e-17, 1.872815e-18, -2.573162e-22, 9.539079e-27),
    19: (0.0, -1.195187e-08, -1.416116e-13, -6.27882e-19, -4.370204e-24, -8.269803e-28, -1.146333e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (373.12, 12.974, 1.5602),  # 1
    (164.628, 47.146, None),
    (-3359.229, 32.768, 1.5602),
    (-218.105, 86.869, None),
    (2738.452, 28.445, 1.5602),  # 5
    (-304.496, 3.53, None),
    (118.714, 38.686, 1.5602),
    (395.116, 54.147, None),
    (-185.784, 14.201, 1.5602),
    (155.206, 27.288, None),  # 10
    (-141.565, 12.48, 1.5602),
    (114.106, 26.423, None),
    (-204.014, 18.463, 1.5602),
    (-353.327, 71.915, None),
    (-2046.298, 46.133, 1.5602),  # 15
    (-200.916, 1.0, None),
    (890.257, 38.648, 1.5602),
    (-337.058, 124.746, None),
    (444.27, 35.791, 1.5602),
    (-539.937, 1.293, None),  # 20
    (156.861, 56.316, 1.5602),
    (493.741, 60.723, None),
    (162.767, 17.902, 1.5602),
    (87.061, 4.114, None),
    (74.355, 33.695, 1.5602),  # 25
    (171.271, 29.999, None),  # 26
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
