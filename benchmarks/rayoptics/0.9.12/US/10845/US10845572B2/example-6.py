"""Camera lens, 6 elements, 18.45 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000225513, 5.62684e-06, -3.11498e-07, 2.96319e-08, -9.92939e-10, 1.49463e-11),
    10: (0.0, 0.000267595, -7.23834e-08, 0.0, 0.0, 0.0, 0.0),
    11: (8.02127, 0.000635106, 1.02195e-05, -9.60305e-08, 6.19345e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.798, 0.7, 1.58313),  # 1
    (12.11, 2.46, None),
    (-16.845, 0.6, 1.61293),
    (8.688, 2.98, 1.83481),
    (-20.339, 1.1, None),  # 5
    (0.0, 1.21, None),
    (11.799, 2.94, 1.83481),
    (-8.814, 0.5, 1.6727),
    (11.699, 1.6, None),
    (-17.164, 1.0, 1.9027),  # 10
    (-18.04, 13.039, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.699907, None),  # 13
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
