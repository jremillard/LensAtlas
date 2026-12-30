"""Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.64328e-09, 2.89652e-13, 8.76203e-18, -1.01393e-22),
    6: (0.0, 6.5555e-09, 7.5069e-14, -3.75816e-19, -2.75978e-24),
    7: (0.0, 9.47631e-09, 2.4789e-13, 3.74299e-18, 2.6394e-22),
    11: (0.0, 9.47631e-09, 2.4789e-13, 3.74299e-18, 2.6394e-22),
    12: (0.0, 6.5555e-09, 7.5069e-14, -3.75816e-19, -2.75978e-24),
    16: (0.0, 4.27427e-09, 4.11417e-14, 2.04209e-19, -7.10805e-24),
    19: (0.0, 5.64196e-09, -3.62399e-16, -2.63491e-18, 4.20225e-23),
    21: (0.0, -3.14496e-08, 1.85759e-14, -1.61021e-18, -4.15788e-22),
    24: (0.0, -3.37626e-08, 1.60965e-13, -7.35123e-18, 4.41992e-22),
    28: (0.0, -1.52895e-07, -6.65509e-11, 9.88785e-14, -5.20573e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, 1.56),  # 1
    (0.0, 21.056466, None),
    (-410.25845, 19.2, 1.56),
    (7622.04648, 97.81442, None),
    (442.0584, 38.0, 1.56),  # 5
    (-460.79557, 637.333293, None),
    (-181.36058, 24.0, 1.56),
    (-2202.35929, 34.55979, None),
    (-295.90336, -34.55979, "mirror"),
    (-2202.35929, -24.0, 1.56),  # 10
    (-181.36058, -637.333293, None),
    (-460.79557, -38.0, 1.56),
    (442.0584, -8.6, None),
    (0.0, 410.0, "mirror"),
    (0.0, -107.846514, "mirror"),  # 15
    (-271.59461, -40.0, 1.56),
    (-294.15246, -221.080055, None),
    (-736.15276, -50.0, 1.56),
    (534.11818, -63.960648, None),
    (-178.13615, -46.0, 1.56),  # 20
    (-558.0763, -31.709633, None),
    (0.0, -107.125047, None),
    (-124.45291, -40.0, 1.56),
    (-701.0149, -2.857325, None),
    (-187.95248, -35.0, 1.56),  # 25
    (-535.34602, -0.651637, None),
    (-195.99609, -46.806762, 1.56),
    (7665.52661, -6.232089, None),  # 28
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
