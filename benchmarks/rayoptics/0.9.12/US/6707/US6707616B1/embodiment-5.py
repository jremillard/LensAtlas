"""Lens with mirror for 157 nm wafer scanners, NA 0.6, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 26
EPD = 1.0  # no value depends on it
DISTANCE = 83.47242  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.77914e-09, 2.6764e-13, 7.49968e-18, 1.70456e-22),
    6: (0.0, -1.61751e-09, -4.21807e-14, 3.55946e-19, 6.65954e-24),
    8: (0.0, 2.06937e-09, 3.95989e-14, -8.56301e-20, -2.86013e-24),
    10: (0.0, -1.99929e-09, 3.48648e-14, 3.35332e-19, 2.86698e-23),
    12: (0.0, -1.99929e-09, 3.48648e-14, 3.35332e-19, 2.86698e-23),
    14: (0.0, 2.06937e-09, 3.95989e-14, -8.56301e-20, -2.86013e-24),
    16: (0.0, -1.61751e-09, -4.21807e-14, 3.55946e-19, 6.65954e-24),
    21: (0.0, -1.26585e-08, -1.59095e-13, -1.32303e-18, -2.13107e-23),
    24: (0.0, 3.87097e-09, 1.24414e-14, 7.95736e-20, -9.48948e-25),
    28: (0.0, -3.20229e-09, 1.80878e-14, -9.25279e-21, -8.00264e-24),
    29: (0.0, 3.20579e-08, 2.6532e-12, 1.83993e-16, 7.51169e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-231.87193, 20.0, 1.56),  # 1
    (-244.79824, 50.0, None),
    (-513.7247, 30.0, 1.56),
    (-258.44409, 326.710153, None),
    (1231.09312, 20.0, 1.56),  # 5
    (360.37184, 153.952382, None),
    (247.93778, 70.0, 1.56),
    (-3176.57963, 258.163716, None),
    (-160.72124, 20.0, 1.56),
    (47747.21102, 142.114876, None),  # 10
    (-465.25991, -142.114876, "mirror"),
    (47747.21102, -20.0, 1.56),
    (-160.72124, -258.163716, None),
    (-3176.57963, -70.0, 1.56),
    (247.93778, -153.952382, None),  # 15
    (360.37184, -20.0, 1.56),
    (1231.09312, -326.710153, None),
    (-258.44409, -30.0, 1.56),
    (-513.7247, -7.0, None),
    (0.0, 175.0, "mirror"),  # 20
    (-4661.49096, 30.0, 1.56),
    (-698.03846, 447.687777, None),
    (0.0, -498.922351, "mirror"),
    (-411.542, -70.0, 1.56),
    (816.05499, -3.0, None),  # 25
    (0.0, -5.0, None),
    (-221.06022, -60.0, 1.56),
    (-586.68226, -173.02851, None),
    (-141.10262, -104.3868, 1.56),
    (772.99694, -14.234034, None),  # 30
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
