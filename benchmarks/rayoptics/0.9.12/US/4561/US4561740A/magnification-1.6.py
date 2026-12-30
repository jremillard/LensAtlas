"""Speaker desk projector, 1.6 times, without the two extra lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3.201  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.90131, 1.41e-10, 4.27e-15),
    3: (0.88711, -5.18e-10, -1.01e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.03, 1.4913),  # 1
    (-205.4232, 17.46, None),
    (178.2214, 2.03, 1.4913),
    (0.0, 478.9, None),
    (112.047, 12.55, 1.5225),  # 5
    (-112.047, 7.1, None),
    (-59.44, 3.65, 1.5814),
    (221.433, 6.818, None),
    (-99.45, 11.12, 1.5311),
    (-50.9, 764.791, None),  # 10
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
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
