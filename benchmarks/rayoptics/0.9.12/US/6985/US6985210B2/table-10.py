"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 493.9384  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (-27.686599, 1.32694e-15, 2.00546e-20, -8.49471e-25),
    2: (-3.998204, 4.03849e-15, -6.15047e-20, 2.73303e-25),
    3: (0.424198, 1.58766e-15, -8.27965e-20, 2.80328e-24),
    4: (0.023155, 2.46048e-17, -1.08266e-22, 3.75259e-28),
    5: (2.902916, 1.55628e-12, -6.71619e-17, -5.30379e-21),
    6: (0.072942, 2.96285e-16, 3.99125e-21, 4.55007e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3144.6540880503, -413.0257, "mirror"),  # 1
    (1053.4299679757, 747.822, "mirror"),
    (788.9421863166, -498.5484, "mirror"),
    (807.4283407348, 889.9014, "mirror"),
    (303.1295090514, -281.5288, "mirror"),  # 5
    (360.2785673883, 341.449, "mirror"),  # 6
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
