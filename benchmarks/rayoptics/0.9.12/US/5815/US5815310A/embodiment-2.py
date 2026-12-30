"""Six-mirror lithography system for 193 nm, 4 times smaller, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 672.354  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.24506e-12, -1.06529e-15, 1.40153e-20, -1.45525e-26, 0.0),
    2: (0.0, 2.70239e-08, 6.29102e-12, 1.39941e-15, -1.11823e-19, 3.43046e-23),
    3: (0.0, 3.47651e-10, 1.86467e-16, -3.27086e-20, 1.15234e-25, 0.0),
    4: (0.0, -6.10242e-11, 7.82453e-16, -8.98158e-21, -4.15911e-26, 0.0),
    5: (0.0, 1.67615e-07, 1.75232e-11, 8.40253e-16, 8.38291e-20, 6.03283e-23),
    6: (0.0, 5.24492e-10, 8.43072e-15, 4.12933e-19, -9.7652e-24, 5.1581e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-543.0916033, -264.5379, "mirror"),  # 1
    (-290.050962, 390.2371, "mirror"),
    (-1351.424401, -260.0, "mirror"),
    (687.3655341, 440.5871, "mirror"),
    (224.9921253, -186.2863, "mirror"),  # 5
    (226.1041798, 206.2863, "mirror"),  # 6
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
