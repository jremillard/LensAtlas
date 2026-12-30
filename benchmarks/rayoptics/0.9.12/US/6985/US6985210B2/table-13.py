"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 380.3445  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.35378e-09, 5.36841e-14, -7.86902e-19, -5.07886e-24, 0.0),
    2: (0.0, 1.68187e-08, 2.0557e-12, 2.4271e-16, 5.69764e-20, 0.0),
    3: (-2.760663, 0.0, -3.55779e-15, 1.03881e-19, -3.64996e-24, 0.0),
    4: (0.019273, 0.0, 5.82746e-18, -1.77496e-22, 1.64954e-27, -6.20361e-33),
    5: (11.6888968, 0.0, -5.53902e-12, -4.32712e-16, -1.54425e-19, 0.0),
    6: (-0.002567, 0.0, -6.78955e-16, -8.39621e-21, -2.95854e-25, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1249.5626530714, -229.082, "mirror"),  # 1
    (2499.8750062497, 366.6528, "mirror"),
    (877.4700782703, -437.9153, "mirror"),
    (776.6809317064, 924.0974, "mirror"),
    (268.0914835378, -353.084, "mirror"),  # 5
    (415.9958733209, 397.084, "mirror"),  # 6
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
