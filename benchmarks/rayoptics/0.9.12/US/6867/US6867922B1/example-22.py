"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 98.214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.65079e-08, -9.230325e-13, 5.957551e-17, -2.805723e-20, 4.592119e-24, -2.738347e-28),
    8: (0.0, 1.769184e-07, 1.795818e-12, -3.786678e-16, -3.120635e-19, 7.179478e-23, -7.666732e-27),
    12: (0.0, -1.662398e-09, 1.085256e-13, -3.042158e-18, 7.7064e-22, -3.545587e-26, 3.177747e-30),
    18: (0.0, -1.731542e-08, -4.620024e-12, -2.904976e-16, -2.146101e-20, -1.843132e-25, -3.62119e-28),
    23: (0.0, 9.56298e-09, 1.835166e-13, 4.699629e-18, 1.232888e-22, -1.671856e-27, 1.331041e-31),
    26: (0.0, -5.523449e-09, -4.344737e-13, -4.397292e-18, -1.896027e-22, 1.392972e-27, -2.305348e-31),
    33: (0.0, 2.159918e-07, 1.616246e-11, 8.393394e-16, -2.980107e-18, 7.162464e-22, -2.67524e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 35.283, 1.5602),  # 1
    (-202.253, 1.0, None),
    (196.472, 21.687, 1.5602),
    (0.0, 1.0, None),
    (163.84, 20.913, 1.5602),  # 5
    (108.642, 18.007, None),
    (0.0, 11.0, 1.5602),
    (142.097, 21.663, None),
    (-196.412, 11.0, 1.5602),
    (211.337, 68.733, None),  # 10
    (0.0, 26.757, 1.5602),
    (-223.854, 1.0, None),
    (693.208, 33.377, 1.5602),
    (-259.524, 1.0, None),
    (349.6, 29.343, 1.5602),  # 15
    (-488.748, 59.416, None),
    (0.0, 11.0, 1.5602),
    (177.628, 22.57, None),
    (-171.815, 11.0, 1.5602),
    (148.088, 96.964, None),  # 20
    (0.0, 31.152, None),
    (0.0, 25.233, 1.5602),
    (-283.913, 8.408, None),
    (274.841, 38.513, 1.5602),
    (-1832.307, 100.711, None),  # 25
    (239.348, 33.96, 1.5602),
    (0.0, 1.033, None),
    (169.199, 32.449, 1.5602),
    (540.334, 1.0, None),
    (120.352, 44.3, 1.5602),  # 30
    (86.48, 3.768, None),
    (93.41, 41.306, 1.5602),
    (100.526, 37.24, None),  # 33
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
