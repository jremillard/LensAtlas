"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.013965, -6.7406e-07, 3.29871e-10, -1.66152e-11, -2.4419e-14),
    6: (-0.004581, -1.20696e-05, 2.31282e-07, -6.93064e-09, 2.30984e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.215, 5.5, 1.72916),  # 1
    (107.097, 2.113, 1.78472),
    (42.713, 0.1, None),
    (14.911, 3.443, 1.84666),
    (10.314, 10.323, None),  # 5
    (-9.086, 2.76, 1.74077),
    (-12.365, 0.1, None),
    (-127.467, 1.0, 1.68893),
    (73.175, 5.569, 1.72916),
    (-21.007, 27.05, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.106708, None),  # 12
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
