"""Projection television lens corrected for color, with 5 lenses, f = 122.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.01, 1.28e-07, 3.6e-12, -3.84e-17, -7.1e-21, -2.34e-23, 8.53e-27),
    4: (0.01, 2.07e-07, 1.86e-11, -6.34e-16, 4.54e-19, -1.23e-22, 1.31e-26),
    9: (1.0, -1.71e-06, 1.09e-09, -5.41e-13, 7.11e-17, 4.66e-20, -1.4e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-257.878, 8.0, 1.491),  # 1
    (-331.047, 81.171, None),
    (92.782, 22.0, 1.491),
    (25709.727, 0.2, None),
    (188.812, 5.644, 1.717),  # 5
    (89.913, 0.25, None),
    (89.284, 31.9, 1.517),
    (-176.24, 75.781, None),
    (-60.166, 2.352, 1.491),
    (0.0, 11.94339, None),  # 10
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
