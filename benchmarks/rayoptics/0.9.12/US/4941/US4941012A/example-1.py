"""Zoom objective of a camera finder, 5 elements, at focal length 12.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 9.9485e-05, -2.7888e-07, 9.1165e-09, 0.0),
    11: (0.0, 3.0403e-05, 8.3713e-07, -4.7674e-08, 7.8973e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-193.9146, 1.5593, 1.49216),  # 1
    (19.5937, 13.499, None),
    (0.0, 10.854, None),
    (26.9942, 2.0006, 1.72916),
    (-70.3255, 1.2097, None),  # 5
    (-13.2007, 1.3403, 1.80518),
    (-56.3597, 1.0002, None),
    (60.6809, 3.0002, 1.49216),
    (-11.1119, 6.156, None),
    (188.4302, 2.4997, 1.49216),  # 10
    (-27.1673, 16.88, None),  # 11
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
