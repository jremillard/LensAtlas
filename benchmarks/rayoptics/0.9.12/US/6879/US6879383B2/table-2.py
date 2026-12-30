"""Dyson lithography lens, same size, NA 0.16, field height 78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.656  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 8.0449  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.94037e-11, -2.15548e-15, 1.64911e-19, -3.82874e-24),
    7: (0.0, 3.94037e-11, -2.15548e-15, 1.64911e-19, -3.82874e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619849),  # 1
    (0.0, 86.0, 1.469617),
    (-151.476, 59.0, 1.606703),
    (-190.085, 103.0, 1.550556),
    (-324.105, 863.9558, None),  # 5
    (-1200.86, -863.9558, "mirror"),
    (-324.105, -103.0, 1.550556),
    (-190.085, -59.0, 1.606703),
    (-151.476, -86.0, 1.469617),
    (0.0, -80.0, 1.619849),  # 10
    (0.0, -8.0449, None),  # 11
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
