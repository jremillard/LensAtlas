"""Projection television lens corrected for color, with 5 lenses, f = 134.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.33, -5.94e-08, -1.21e-12, -2.11e-16, 3.21e-21),
    4: (-1.0, 1.43e-07, -1.69e-11, -2.48e-16, 1.58e-19),
    8: (-5.18, 3.98e-08, 5.14e-11, -9.59e-15, 5.04e-19),
    9: (-5.6, -4.59e-06, 1.83e-09, -5.93e-13, 5.13e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (358.451, 12.726, 1.491),  # 1
    (450.038, 107.114, None),
    (110.407, 39.615, 1.491),
    (-153.955, 0.005, None),
    (-186.891, 8.767, 1.59),  # 5
    (181.986, 0.136, None),
    (88.753, 33.59, 1.491),
    (-196.93, 71.639, None),
    (-55.316, 2.5, 1.491),
    (0.0, 10.09225, None),  # 10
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
