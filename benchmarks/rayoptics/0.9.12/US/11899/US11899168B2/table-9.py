"""Miniature camera lens, 3 elements, 4.23 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0304, 0.0115, -0.0362, -0.17, 1.09, -4.9, 11.7, -16.1, 12.0, -3.7),
    2: (18.9117, -0.414, 0.382, -12.2, 75.1, -226.0, 397.0, -417.0, 243.0, -61.5),
    3: (70.2309, -0.0848, 0.883, -14.2, 84.2, -250.0, 426.0, -413.0, 203.0, -35.3),
    4: (-84.9187, 0.274, 1.27, -12.6, 88.5, -372.0, 978.0, -1580.0, 1430.0, -563.0),
    5: (-99.0, -1.76, 8.56, -37.2, 112.0, -228.0, 312.0, -271.0, 136.0, -29.9),
    6: (47.4079, -0.443, 0.813, -1.66, 2.33, -2.24, 1.47, -0.636, 0.165, -0.0196),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2981, 0.814, 1.55),  # 1
    (4.0219, 0.0609, None),
    (9.4141, 0.2541, 1.65),
    (9.6664, 1.4136, None),
    (-1.7973, 0.5591, 1.54),  # 5
    (9.4038, 0.2792, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.304, None),  # 8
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
