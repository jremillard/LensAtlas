"""Camera lens, 5 elements, 15.9306 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.977, -0.0006034, -9.035e-06, -7.674e-08, -1.465e-09, -5.151e-11),
    2: (0.302, -0.0006981, -1.309e-05, 1.753e-08, -1.438e-08, 7.641e-11),
    9: (-36.0, -0.0005213, -7.54e-06, 1.559e-06, -9.919e-08, 2.828e-09),
    10: (99.217, -0.0004031, 1.231e-05, 3.37e-07, -1.39e-08, 5.553e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.8164, 2.3276, 1.53),  # 1
    (6.8556, 1.3133, None),
    (0.0, 5.1329, None),
    (45.4639, 4.6157, 1.62),
    (-13.4185, 0.1, None),  # 5
    (9.4441, 3.2218, 1.64),
    (-38.3398, 3.6207, 1.73),
    (8.361, 2.5338, None),
    (-79.0868, 5.3552, 1.69),
    (83.2104, 0.8558, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 0.5243, None),  # 12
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
