"""Coupling lens and objective for optical discs, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 3
EPD = 0.23  # no value depends on it
DISTANCE = 6.4631  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.83508, 0.0016268, -0.00018039, -2.7708e-06, -5.8152e-06),
    4: (-10.793, 7.2427e-05, -0.0002499, -5.2212e-06, 3.3866e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-25.137, 1.5, 1.51072),  # 1
    (-11.649, 16.3, None),
    (2.12, 2.55, 1.5031),
    (-3.597, 0.5, None),
    (0.0, 1.25, 1.51072),  # 5
    (0.0, 0.9491, None),  # 6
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
