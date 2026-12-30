"""Dot projector lens, 3 lenses, 4 mm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.1638, 0.16697, 0.040416, -6.257, 49.114, -170.95, 290.38, -198.34),
    2: (0.3092, 0.63221, 16.25, -357.64, 5514.7, -45326.0, 198750.0, -348620.0),
    3: (-3.9809, -1.6539, 20.888, -69.103, 116.08, -107.8, 51.813, -9.9543),
    4: (-10.139, -1.607, 20.394, -123.88, 726.83, -2875.9, 6379.6, -5930.2),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8238, 0.7858, 1.63),  # 1
    (1.0212, 0.8149, None),
    (-0.5111, 0.28, 1.63),
    (-0.7742, 0.6603, None),
    (-1.4435, 0.489, 1.79),  # 5
    (-1.0159, -0.3, None),
    (0.0, 700.0, None),  # 7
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
