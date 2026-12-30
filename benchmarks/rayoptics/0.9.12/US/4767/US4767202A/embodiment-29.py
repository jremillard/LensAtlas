"""Optical disc lens, two lenses with one asphere, NA 0.47, laser at a finite distance. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 800.0  # nm
STOP = 3  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 2.66  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.96438, 0.60626, 0.11403, 1.7038, 1.1046),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.2, 1.51078),  # 1
    (0.0, 1.0, None),
    (0.987, 0.75, 1.51078),
    (-437.002, 0.006, 1.51539),
    (-437.002, 0.335, None),  # 5
    (1.457, 0.387, 1.76492),
    (-1.615, 0.466, None),
    (0.0, 0.24, 1.57147),  # 8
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
out["cover_image"] = None  # this program cannot calculate it
print(json.dumps(out))
