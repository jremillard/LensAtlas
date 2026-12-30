"""Coupling lens and objective for optical discs, NA 0.85, 405 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.13  # no value depends on it
DISTANCE = 11.961  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.980965, -0.000719068, -0.000177543, 3.64218e-05, -1.20077e-05, 0.0, 0.0, 0.0),
    4: (-0.682004, 0.0180213, 0.00368416, 0.00140365, 0.000342876, -3.11534e-05, 0.000103341, 1.41728e-05),
    5: (-29.37378, 0.297543, -0.423018, 0.295535, -0.082929, -0.000252257, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (37.967, 0.9, 1.91409),  # 1
    (2.857, 2.0, 1.71548),
    (-6.448, 5.0, None),
    (1.175, 2.602, 1.52523),
    (-1.042, 0.357, None),  # 5
    (0.0, 0.1, 1.6195),
    (0.0, 0.000169, None),  # 7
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
