"""Dyson lithography lens, same size, NA 0.16, field height 80 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.656  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 10.8465  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.75598e-10, 4.73168e-16, 3.85739e-19, -5.12132e-24),
    10: (0.0, 3.75598e-10, 4.73168e-16, 3.85739e-19, -5.12132e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619849),  # 1
    (0.0, 72.5, 1.469617),
    (-162.62, 58.0, 1.606703),
    (-256.821, 3.0, None),
    (-243.113, 99.0, 1.550556),  # 5
    (-293.337, 826.654, None),
    (-1155.917, -826.654, "mirror"),
    (-293.337, -99.0, 1.550556),
    (-243.113, -3.0, None),
    (-256.821, -58.0, 1.606703),  # 10
    (-162.62, -72.5, 1.469617),
    (0.0, -80.0, 1.619849),
    (0.0, -10.8465, None),  # 13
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
