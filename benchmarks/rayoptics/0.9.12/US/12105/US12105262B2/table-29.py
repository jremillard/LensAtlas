"""Camera lens, 5 elements, 16.1682 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.789, -0.0006707, -4.672e-06, 4.026e-09, 2.363e-09, -9.123e-11),
    2: (0.157, -0.0009372, -8.702e-06, 3.886e-08, 4.781e-09, -3.73e-10),
    9: (-34.5, -0.001922, -1.81e-05, 1.429e-06, -1.064e-07, 3.891e-09),
    10: (-94.6, -0.0002684, -6.252e-05, 4.908e-06, -1.734e-07, 2.805e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.7194, 2.1629, 1.6),  # 1
    (6.9792, 2.8985, None),
    (0.0, 4.0139, None),
    (10.6907, 2.8794, 1.62),
    (57.9895, 1.3246, None),  # 5
    (10.4606, 4.0, 1.62),
    (-14.5603, 3.8277, 1.73),
    (93.2907, 2.1854, None),
    (-27.315, 4.7564, 1.69),
    (15.6972, 0.5665, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.5452, None),  # 12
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
