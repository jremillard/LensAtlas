"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 443.7069  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (-58.23884, 2.14093e-15, 2.29498e-20),
    2: (-4.160335, 1.54696e-15, 8.15622e-21),
    3: (-2.136423, -1.78563e-16, 3.45455e-20),
    5: (2.909987, 7.90123e-13, 7.04899e-17),
    6: (0.062534, 2.79526e-16, 7.00741e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2834.4671201814, -358.4667, "mirror"),  # 1
    (1020.7102101642, 749.0147, "mirror"),
    (848.4426834545, -494.6729, "mirror"),
    (804.1041475692, 890.676, "mirror"),
    (295.1315106011, -281.6969, "mirror"),  # 5
    (358.8602598148, 341.701, "mirror"),  # 6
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
