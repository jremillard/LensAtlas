"""Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 397.959  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.651069, 2.374926e-08, 1.702835e-12, 1.390779e-17, 2.614732e-20, -7.722632e-24, 7.560718e-28),
    2: (-4.0, -1.043013e-08, -1.51762e-13, 4.98619e-18, -2.37168e-21, 2.760856e-25, -1.354385e-29),
    3: (-0.07638388, -1.823532e-10, -2.150504e-16, -1.108786e-21, 1.340316e-26, -1.379314e-31, 5.943291e-37),
    6: (-3.827967, -8.674101e-09, -1.051516e-13, -5.752138e-18, 6.145431e-22, -5.871993e-26, 2.213211e-30),
    11: (0.0, 4.892931e-08, -5.416482e-13, 5.381903e-16, 1.678633e-20, -6.073286e-24, 6.405299e-28),
    12: (0.0, 7.048042e-08, 2.284679e-12, -9.626527e-16, 3.338522e-19, -4.157626e-23, 2.508234e-27),
    14: (0.0, -3.92414e-08, -8.58264e-12, 1.843538e-15, -3.326077e-19, 2.612172e-24, 2.192107e-27),
    17: (0.0, 8.970756e-07, 3.40222e-11, 3.720934e-14, 1.39515e-17, -5.673999e-21, 3.032464e-24),
    18: (0.0, 7.110875e-07, -5.771239e-11, 5.210874e-14, -9.240921e-18, 6.249971e-21, 9.050086e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-447.799, -347.959, "mirror"),  # 1
    (11489.229, 811.432, "mirror"),
    (-804.784, -422.009, "mirror"),
    (-1121.103, -15.0, 1.56),
    (-431.869, -5.561, None),  # 5
    (-1235.236, 5.561, "mirror"),
    (-431.869, 15.0, 1.56),
    (-1121.103, 423.009, None),
    (0.0, 56.691, None),
    (-128.913, 19.56, 1.56),  # 10
    (-108.272, 0.309, None),
    (124.318, 28.713, 1.56),
    (694.622, 0.1, None),
    (78.512, 42.819, 1.56),
    (219.566, 9.184, None),  # 15
    (-741.75, 15.0, 1.56),
    (92.545, 14.848, None),
    (73.579, 20.344, 1.56),
    (-2120.514, 30.0, None),  # 19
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
