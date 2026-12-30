"""Extreme ultraviolet lens with 4 pierced mirrors, 100 times smaller, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.85  # no value depends on it
DISTANCE = 1684.0346  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.721125, -1.13241e-06, -7.44173e-10, -1.20959e-13, 1.82841e-16, 5.01736e-33, 2.59205e-34),
    2: (0.37472, -1.34649e-07, -2.20696e-11, -3.8707e-15, -5.51394e-19, -7.6182e-23, -4.74274e-26),
    3: (-8.138119, 3.08966e-10, 8.8305e-14, 1.52159e-20, 1.03323e-23, -8.43173e-29, 2.01064e-33),
    4: (1.243485, 4.66665e-10, -4.05558e-15, 4.03013e-20, -5.9469e-25, 6.74937e-30, -3.83976e-35),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.269179, -68.8152, "mirror"),  # 1
    (80.043608, 344.7808, "mirror"),
    (-612.63999, -204.7447, "mirror"),
    (454.30798, 244.7445, "mirror"),  # 4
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
