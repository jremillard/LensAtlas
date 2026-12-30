"""Endoscope objective, 10 elements, 1.441 mm, f/3.486. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.8038, 0.00075461, 0.00056034, -0.00018566),
    2: (-0.1138, 0.0025141, -0.00072518, 0.0045926),
    6: (0.0, 0.0, 0.0, 0.06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9142, 0.4, 1.81093),  # 1
    (1.0606, 0.84, None),
    (-18.377, 0.5, 2.00912),
    (2.634, 1.2, 1.85504),
    (-8.532, 0.547, None),  # 5
    (0.0, 0.35, 1.65425),
    (-35.645, 0.72, None),
    (0.0, 0.4, 2.00912),
    (9.972, 0.78, 1.80642),
    (-3.375, 0.08, None),  # 10
    (24.688, 0.9, 1.73234),
    (-2.782, 0.53, 1.93429),
    (-5.625, 0.35, None),
    (0.0, 0.4, 1.47311),
    (0.0, 0.679, None),  # 15
    (3.375, 1.3, 1.73234),
    (-3.375, 0.35, 2.00912),
    (8.042, 0.856, None),
    (0.0, 0.5, 1.51825),
    (0.0, 0.36, 1.507),  # 20
    (0.0, 0.0, None),  # 21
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
