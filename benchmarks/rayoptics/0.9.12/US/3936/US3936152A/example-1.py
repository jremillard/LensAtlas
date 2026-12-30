"""Binocular magnifier for a small bright screen, 5 elements, f 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.0350869e-06, -1.3712518e-08, 2.2478209e-11, -1.1904954e-14),
    8: (-1.0, 1.5410828e-07, -7.7980634e-10, -8.2352009e-13, 6.8468427e-16),
    10: (-1.0, -5.6828165e-10, 1.6465498e-09, -9.6092972e-13, 9.2018506e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-40.4, 6.8, 1.80518),  # 1
    (-26.8, 0.1, None),
    (494.0, 6.2, 1.713),
    (-191.1, 0.1, None),
    (93.7, 7.9, 1.713),  # 5
    (-755.3, 10.7, None),
    (-154.0, 12.4, 1.713),
    (-47.6, 4.8, None),
    (-137.2, 8.1, 1.713),
    (-52.3, 40.0, None),  # 10
    (0.0, 0.0, None),  # 11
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
