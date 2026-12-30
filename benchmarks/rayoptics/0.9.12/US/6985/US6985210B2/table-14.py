"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 322.585  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.19402e-09, 1.09614e-13, -3.44621e-18, 1.58573e-22, -7.07209e-27, 0.0),
    2: (0.0, 1.69112e-08, 2.39908e-12, 2.89763e-16, 1.00572e-19, 1.84514e-29, 0.0),
    3: (0.0, -8.71271e-10, -1.47622e-15, -3.40869e-20, 4.32196e-24, -2.23484e-28, 0.0),
    4: (0.0, 2.18165e-12, 2.65405e-17, -2.01757e-22, 1.14856e-28, 1.49857e-32, -8.61043e-38),
    5: (0.0, 8.54406e-08, 2.25929e-12, 3.36372e-16, 1.92565e-20, 5.75469e-24, 0.0),
    6: (0.0, -3.61754e-12, -8.29704e-16, -1.5344e-20, -2.24433e-25, -5.91279e-30, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1622.9814168628, -219.3042, "mirror"),  # 1
    (1494.5225747635, 350.5093, "mirror"),
    (714.1275860345, -378.7901, "mirror"),
    (695.7441331376, 861.6988, "mirror"),
    (263.8550274937, -348.5086, "mirror"),  # 5
    (405.3834927842, 384.6281, "mirror"),  # 6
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
