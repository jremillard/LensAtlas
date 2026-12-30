"""Dyson lithography lens, same size, NA 0.16, field height 80 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.656  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 11.8723  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.00608e-10, -6.57538e-15, -6.09077e-19, 2.07002e-24),
    9: (0.0, -8.00608e-10, -6.57538e-15, -6.09077e-19, 2.07002e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619849),  # 1
    (0.0, 64.0, 1.469617),
    (-168.045, 25.0, 1.606703),
    (-257.679, 3.7677, None),
    (-244.388, 136.0, 1.550556),  # 5
    (-296.612, 829.3589, None),
    (-1155.593, -829.3589, "mirror"),
    (-296.612, -136.0, 1.550556),
    (-244.388, -3.7677, None),
    (-257.679, -25.0, 1.606703),  # 10
    (-168.045, -64.0, 1.469617),
    (0.0, -80.0, 1.619849),
    (0.0, -11.8723, None),  # 13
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
