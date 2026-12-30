"""Projection television lens, 109.777 mm F/1.15, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6176.11, -5.29692e-08, -4.16941e-12, -2.52947e-15, 1.45964e-19),
    2: (171.83, 1.49753e-08, 4.54207e-12, -3.92648e-15, 2.01987e-19),
    3: (-0.0994145, -9.15626e-08, 3.44734e-11, -1.58656e-14, 7.0983e-19),
    4: (-1014.5, 4.06665e-07, -2.75475e-11, -5.21818e-15, 2.00138e-18),
    7: (-0.16264, -3.19564e-06, 2.35554e-09, -1.29075e-12, 2.66089e-16),
    8: (-153904.0, -8.33234e-07, 1.08978e-09, -4.28388e-13, 6.10697e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6624.967, 5.0, 1.49383),  # 1
    (1295.518, 112.0, None),
    (67.553, 26.67, 1.49383),
    (700.262, 28.17, None),
    (102.267, 13.7, 1.59143),  # 5
    (0.0, 40.56, None),
    (-54.823, 4.0, 1.49383),
    (-844.766, 26.95, None),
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
