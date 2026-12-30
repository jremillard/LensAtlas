"""Projection television lens of three lenses for a curved tube, 142 mm F/0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 525.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1370.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.958e-08, -6.202e-12, 7.273e-16, 8.549e-20),
    4: (0.0, 4.186e-07, 3.424e-11, 6.976e-15, 2.836e-19),
    5: (0.0, -3.47e-08, -7.809e-12, 2.47e-15, -3.791e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.33, 42.8, 1.5727),  # 1
    (1151.1, 17.23, None),
    (0.0, 5.0, 1.5727),
    (318.7, 43.16, None),
    (223.69, 40.12, 1.5727),  # 5
    (-139.23, 64.28, None),
    (-156.25, 12.0, 1.52),  # 7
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))
