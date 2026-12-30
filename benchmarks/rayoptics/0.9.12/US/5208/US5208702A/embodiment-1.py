"""Endoscope objective, 5 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.026364, 0.022972, -0.0024589, -0.00015767),
    8: (0.0, -0.31167, 0.031984, 0.0036913, -0.00067621),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.9528, 0.3583, 1.51633),  # 1
    (0.8818, 0.9849, None),
    (-20.9482, 1.1354, 1.84666),
    (-2.2149, 0.0671, None),
    (0.0, 1.4493, None),  # 5
    (3.9822, 0.2158, 1.84666),
    (2.0462, 1.1098, 1.58913),
    (-26.5803, 0.1013, None),
    (4.3309, 0.6529, 1.51633),
    (0.0, 1.1943, 1.54814),  # 10
    (0.0, 0.3185, 1.52287),
    (0.0, -0.05667519, None),  # 12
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
                coefs=[*terms],  # starts with r^2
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
