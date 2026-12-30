"""Symmetric wide-angle copying lens, 140 mm F/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -8.5055e-08, 3.9236e-11, -2.9988e-14, 1.1059e-16, 0.0),
    2: (0.0, 6.774e-19, 3.3808e-19, 4.8368e-20, 4.1627e-17, 2.1617e-19),
    16: (0.0, -6.774e-19, -3.3808e-19, -4.8368e-20, -4.1627e-17, -2.1617e-19),
    17: (0.0, 8.5055e-08, -3.9236e-11, 2.9988e-14, -1.1059e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-312.646, 2.186, 1.584),  # 1
    (261.032, 1.285, None),
    (30.741, 7.19, 1.762),
    (58.754, 2.213, None),
    (39.344, 2.014, 1.683),  # 5
    (23.101, 3.248, None),
    (61.378, 5.282, 1.72),
    (128.474, 3.902, None),
    (0.0, 3.902, None),
    (-128.474, 5.282, 1.72),  # 10
    (-61.378, 3.248, None),
    (-23.101, 2.014, 1.683),
    (-39.344, 2.213, None),
    (-58.754, 7.19, 1.762),
    (-30.741, 1.285, None),  # 15
    (-261.032, 2.186, 1.584),
    (312.646, 255.047, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
