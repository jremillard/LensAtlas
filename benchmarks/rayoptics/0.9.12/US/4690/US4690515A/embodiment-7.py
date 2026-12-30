"""Compact projection television lens of three lenses, 107.272 mm F/1.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.177684, -1.46766e-07, 5.59345e-12, 4.48889e-15, -2.63074e-18),
    2: (0.0, 1.26654e-07, 6.97637e-11, -1.88187e-14, 1.72086e-18),
    5: (-0.298233, -1.11187e-06, 1.74088e-09, -1.1104e-12, 4.17534e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.279, 24.75, 1.49383),  # 1
    (933.523, 53.34, None),
    (121.118, 13.86, 1.66152),
    (-549.439, 35.18, None),
    (-41.337, 4.0, 1.49383),  # 5
    (0.0, 15.0, 1.4),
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
