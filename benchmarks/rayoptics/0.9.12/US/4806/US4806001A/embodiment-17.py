"""Endoscope objective, 7 elements, 1 mm, f/3.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-1.0, 0.051666, 0.1371),
    14: (-1.0, 0.17323, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.0105, 0.3592, 1.883),  # 1
    (0.8194, 0.7184, None),
    (9.2577, 0.3592, 1.53172),
    (-30.2947, 0.3879, None),
    (2.6624, 0.5029, 1.72825),  # 5
    (-3.7679, 0.1252, None),
    (0.0, 0.274, None),
    (4.8937, 0.6552, 1.58913),
    (-0.8923, 0.2874, 1.80518),
    (-1.5847, 0.1901, None),  # 10
    (2.5445, 0.5029, 1.6583),
    (-34.1731, 0.3, None),
    (-1.3263, 0.2514, 1.80518),
    (-7.545, 0.3471, None),
    (0.0, 0.7184, 1.54869),  # 15
    (0.0, -0.09920753, None),  # 16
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
