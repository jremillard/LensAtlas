"""Lens for a micromirror projector: wide projection lens, magnification 1/75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.64  # no value depends on it
DISTANCE = 940.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -1.4732e-05, -2.5711e-08, -3.1031e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (128.643, 3.4, 1.497),  # 1
    (19.866, 6.9, None),
    (31.541, 4.3, 1.493),
    (18.345, 34.0, None),
    (22.373, 2.4, 1.618),  # 5
    (12.227, 2.1, None),
    (16.628, 2.4, 1.67339),
    (-399.082, 0.0, None),
    (0.0, 9.45, None),
    (-50.979, 2.5, 1.7552),  # 10
    (20.485, 6.2, 1.618),
    (-22.02, 1.6, None),
    (-9048.956, 1.8, 1.6815),
    (24.696, 3.8, None),
    (-196.973, 4.3, 1.497),  # 15
    (-27.221, 0.3, None),
    (34.349, 7.2, 1.497),
    (-37.552, 7.0, None),
    (0.0, 24.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.75, 1.50847),
    (0.0, 1.224765, None),  # 22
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
