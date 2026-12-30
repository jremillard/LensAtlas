"""Coupling lens and objective for optical discs, NA 0.85, 405 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.12  # no value depends on it
DISTANCE = 11.961  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.980965, -0.000719068, -0.000177543, 3.64218e-05, -1.20077e-05, 0.0, 0.0, 0.0),
    4: (-0.452646, 0.00571669, -0.00591147, 0.00721339, -0.00398819, 0.000390519, 0.000446956, -0.000135385),
    5: (-185.75158, 0.281279, -0.742134, 0.66768, -0.19529, -0.00025228, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (37.967, 0.9, 1.91409),  # 1
    (2.857, 2.0, 1.71548),
    (-6.448, 5.0, None),
    (1.434, 2.75, 1.71558),
    (-2.118, 0.29, None),  # 5
    (0.0, 0.1, 1.6195),
    (0.0, 0.0013606, None),  # 7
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
