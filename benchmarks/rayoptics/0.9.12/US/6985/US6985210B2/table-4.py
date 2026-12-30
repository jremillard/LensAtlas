"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 786.7828  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (36.028, 2.7656e-09, 1.3237e-14, 5.6475e-20, 1.4711e-23),
    3: (-3.0142, 3.2384e-10, -6.8499e-16, -1.8748e-20, 1.0985e-24),
    5: (1.9328, -1.6611e-08, -4.9082e-13, 2.9169e-17, -3.8673e-27),
    6: (-0.12442, -1.0927e-11, 2.7712e-16, -2.0608e-21, 3.6395e-26),
    7: (8.5377, -6.9001e-09, -2.2929e-13, -8.9645e-18, -2.1791e-27),
    8: (0.14526, 3.2069e-11, 3.3003e-16, 5.1329e-21, -1.7296e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1522.9647, -275.3849, "mirror"),  # 1
    (0.0, -461.3979, None),
    (922.8035, 452.3057, "mirror"),
    (0.0, 95.0, None),
    (273.0204, -218.5016, "mirror"),  # 5
    (511.132, 834.1959, "mirror"),
    (434.1472, -326.2172, "mirror"),
    (440.9571, 363.2172, "mirror"),  # 8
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
