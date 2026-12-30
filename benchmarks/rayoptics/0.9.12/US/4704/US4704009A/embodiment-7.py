"""Projection television lens, 106.333 mm F/1.15, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (57945.5, -6.18619e-09, 2.79437e-13, -1.46662e-15, 3.73496e-20),
    2: (171.83, 7.84608e-08, 2.02139e-11, -4.496e-15, 3.28235e-19),
    3: (-0.0994145, -1.30086e-07, 2.53125e-11, -1.72662e-14, 2.53377e-18),
    4: (-1014.5, 5.34556e-07, -2.62827e-12, 3.29229e-15, 2.4211e-18),
    7: (-0.16264, -4.30942e-06, 3.06271e-09, -1.86265e-12, 2.21247e-16),
    8: (-153904.0, -9.26936e-07, 8.96134e-10, -3.61631e-13, 5.35283e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-22696.2, 8.4, 1.49383),  # 1
    (1098.573, 112.0, None),
    (65.412, 24.91, 1.49383),
    (931.499, 7.7, None),
    (347.0, 14.0, 1.59143),  # 5
    (-198.394, 58.61, None),
    (-56.705, 4.0, 1.49383),
    (2034.267, 21.17, None),
    (0.0, 11.3, 1.50701),  # 9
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
