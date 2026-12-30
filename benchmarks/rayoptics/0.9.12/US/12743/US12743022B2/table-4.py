"""Lithography lens for the i-line, 1:1, large field, design N343a. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 57.8  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.502414e-07, -4.134066e-11, -1.009207e-15, 5.203906e-19, -5.751903e-23, 2.870459e-27),
    2: (0.0, 2.926858e-07, -3.546123e-11, 4.957139e-16, 1.734823e-19, -1.529489e-23, 4.714738e-28),
    10: (0.0, 1.351396e-07, 4.038608e-12, -2.48771e-16, 1.551639e-20, -1.405004e-23, 3.258394e-29),
    13: (0.0, 9.457687e-08, 2.360083e-12, -1.11083e-16, 9.206137e-21, -1.990656e-24, 2.67865e-28),
    33: (0.0, -9.457687e-08, -2.360083e-12, 1.11083e-16, -9.206137e-21, 1.990656e-24, -2.67865e-28),
    36: (0.0, -1.351396e-07, -4.038608e-12, 2.48771e-16, -1.551639e-20, 1.405004e-23, -3.258394e-29),
    44: (0.0, -2.926858e-07, 3.546123e-11, -4.957139e-16, -1.734823e-19, 1.529489e-23, -4.714738e-28),
    45: (0.0, -4.502414e-07, 4.134066e-11, 1.009207e-15, -5.203906e-19, 5.751903e-23, -2.870459e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-139.359, 23.493, 1.474477),  # 1
    (-317.928, 0.999, None),
    (324.384, 47.144, 1.474477),
    (-284.373, 29.328, None),
    (152.215, 47.512, 1.474477),  # 5
    (-898.785, 38.018, None),
    (-224.903, 6.999, 1.474477),
    (211.078, 19.405, None),
    (363.178, 20.33, 1.474477),
    (-234.067, 24.784, None),  # 10
    (-135.545, 6.997, 1.474477),
    (170.803, 38.01, None),
    (-1050.726, 13.849, 1.474477),
    (-305.455, 22.876, None),
    (-95.19, 6.998, 1.619068),  # 15
    (-10858.385, 6.731, None),
    (-1032.176, 31.098, 1.474477),
    (-136.299, 1.014, None),
    (-1050.186, 26.605, 1.474477),
    (-184.274, 1.048, None),  # 20
    (1483.193, 25.695, 1.474477),
    (-264.183, 3.281, None),
    (0.0, 3.281, None),
    (264.183, 25.695, 1.474477),
    (-1483.193, 1.048, None),  # 25
    (184.274, 26.605, 1.474477),
    (1050.186, 1.014, None),
    (136.299, 31.098, 1.474477),
    (1032.176, 6.731, None),
    (10858.385, 6.998, 1.619068),  # 30
    (95.19, 22.876, None),
    (305.455, 13.849, 1.474477),
    (1050.726, 38.01, None),
    (-170.803, 6.997, 1.474477),
    (135.545, 24.784, None),  # 35
    (234.067, 20.33, 1.474477),
    (-363.178, 19.405, None),
    (-211.078, 6.999, 1.474477),
    (224.903, 38.018, None),
    (898.785, 47.512, 1.474477),  # 40
    (-152.215, 29.328, None),
    (284.373, 47.144, 1.474477),
    (-324.384, 0.999, None),
    (317.928, 23.493, 1.474477),
    (139.359, 57.8, None),  # 45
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
