"""Compact projection television lens of three lenses, 105.591 mm F/1.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00822051, -2.97488e-07, 3.1972e-11, -1.96955e-14, 3.76861e-18),
    2: (0.0, 1.67317e-07, 4.0903e-11, 9.18299e-15, 2.4862e-18),
    5: (-0.142426, -1.04799e-05, 4.09255e-09, 2.76216e-12, -2.00208e-15),
    6: (0.0, -7.66911e-06, 3.85597e-09, -7.76261e-13, -3.21834e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.595, 23.0, 1.49383),  # 1
    (755.259, 50.03, None),
    (194.743, 11.0, 1.59143),
    (-153.513, 39.88, None),
    (-58.399, 4.0, 1.49383),  # 5
    (211.964, 11.67, None),
    (0.0, 11.3, 1.50701),  # 7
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
