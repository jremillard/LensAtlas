"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 57.331  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.21495e-08, 9.73748e-13, -4.86853e-17, 1.34711e-21),
    27: (0.0, 1.39028e-08, 1.39351e-13, 2.09333e-18, 1.65121e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-153.1541, 23.661, 1.56033),  # 1
    (-230.8002, 0.5, None),
    (235.6958, 15.0, 1.56033),
    (210.0, 96.454, None),
    (-124.5527, 15.014, 1.56033),  # 5
    (-223.1037, 2.735, None),
    (-1189.4584, 29.677, 1.56033),
    (-231.4485, 3.773, None),
    (1693.4491, 25.538, 1.56033),
    (-482.0075, 6.363, None),  # 10
    (449.2508, 24.083, 1.56033),
    (-5305.8747, 70.0, None),
    (0.0, 65.0, 1.56033),
    (0.0, -65.0, "mirror"),
    (0.0, -6.748, None),  # 15
    (710.0054, -15.0, 1.56033),
    (-371.7333, -20.039, None),
    (516.7041, 20.039, "mirror"),
    (-371.7333, 15.0, 1.56033),
    (710.0054, 6.748, None),  # 20
    (0.0, 65.0, 1.56033),
    (0.0, 65.0, 1.56033),
    (0.0, 0.5, None),
    (332.3467, 15.306, 1.56033),
    (168.1156, 130.0, None),  # 25
    (0.0, -100.0, "mirror"),
    (-443.0711, -23.168, 1.56033),
    (733.1198, -10.0, None),
    (0.0, -10.0, None),
    (-286.7891, -25.014, 1.50146),  # 30
    (7561.5538, -10.137, None),
    (492.8999, -25.0, 1.56033),
    (1269.2772, -58.855, None),
    (-1033.9777, -25.0, 1.56033),
    (432.9074, -0.5, None),  # 35
    (-229.562, -26.638, 1.56033),
    (2047.5408, -0.5, None),
    (-127.6925, -24.732, 1.50146),
    (-419.1295, -9.601, None),
    (833.6161, -36.247, 1.56033),  # 40
    (973.7202, -0.5, None),
    (-1242.0973, -56.0, 1.56033),
    (23719.9498, -12.0, None),  # 43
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
