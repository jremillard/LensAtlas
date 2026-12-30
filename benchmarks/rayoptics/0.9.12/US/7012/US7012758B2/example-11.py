"""Wide-angle projection lens for a mirror chip, 10.3 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.137677, 8.83366e-07, -5.01245e-10, -7.21272e-13, 1.09215e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.749, 5.3, 1.5891),  # 1
    (47.1267, 8.5424, None),
    (57.1177, 4.0, 1.5251),
    (29.8856, 25.3512, None),
    (-347.055, 3.0, 1.5891),  # 5
    (39.1129, 95.7448, None),
    (143.399, 3.8457, 1.7433),
    (-262.115, 0.2, None),
    (120.99, 3.3505, 1.62),
    (6334.13, 39.824, None),  # 10
    (0.0, 15.0437, None),
    (-30.4404, 1.0, 1.8061),
    (271.044, 3.0862, 1.4875),
    (-32.101, 11.3702, None),
    (476.919, 1.5, 1.8061),  # 15
    (49.3454, 6.552, 1.4875),
    (-51.1172, 0.2, None),
    (106.68, 4.0831, 1.4875),
    (-91.0747, 0.2, None),
    (49.5118, 5.7027, 1.4875),  # 20
    (-120.639, 7.1, None),
    (0.0, 38.0, 1.6074),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 25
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
