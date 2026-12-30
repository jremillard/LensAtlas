"""Projection lens, 11 elements, 7.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.0995, 1.18688e-05, -1.4248e-08, 9.47371e-12, -2.52553e-15),
    2: (-3.79352, 3.94822e-05, -3.9e-08, 7.57086e-12, 1.19914e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.48659869, 5.1871647, 1.49),  # 1
    (24.467, 11.5376, None),
    (40.8693, 2.6561, 1.81),
    (18.3644, 15.9798, None),
    (-38.7575, 3.0261, 1.59),  # 5
    (24.2943, 10.9957, 1.62),
    (-205.1236, 58.5787, None),
    (50.4026, 7.4922, 1.67),
    (-39.691, 2.2313, 1.85),
    (-125.8994, 43.1842, None),  # 10
    (-288.8269, 6.7403, 1.49),
    (-13.4153, 1.3607, 1.81),
    (-66.1658, 3.0607, None),
    (52.9875, 7.5045, 1.49),
    (-28.1482, 0.1981, None),  # 15
    (37.7023, 1.6335, 1.79),
    (16.2061, 9.611, 1.5),
    (-52.8655, 6.2521, None),
    (0.0, 18.0, 1.52),
    (0.0, 4.0, None),  # 20
    (0.0, 3.0, 1.49),
    (0.0, 0.483, None),  # 22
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
