"""Coupling lens and objective for optical discs, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 3
EPD = 0.16  # no value depends on it
DISTANCE = 16.2127  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.1638, 0.0025672, 1.2369e-06, -2.8199e-06, -6.2843e-07),
    4: (-19.703, 0.0038477, -0.00099858, 0.00011666, -6.2993e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.539, 1.2, 1.51072),  # 1
    (-10.421, 2.02, None),
    (2.855, 3.3, 1.68468),
    (-6.641, 0.1, None),
    (0.0, 1.25, 1.51072),  # 5
    (0.0, 1.4172, None),  # 6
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
print(json.dumps(out))
