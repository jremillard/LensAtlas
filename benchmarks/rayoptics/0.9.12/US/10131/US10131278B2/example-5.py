"""Miniature camera lens, 6 elements, 5.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-20.777, 0.00287776, -0.000375735, -0.000187715, 6.67293e-05, -7.45152e-06, 0.0),
    4: (-1.6691, -0.00374455, 0.000510275, -7.55947e-05, -7.71063e-06, 0.0, 0.0),
    8: (0.0, -0.00129427, -0.000197818, 9.19561e-06, -8.5949e-07, 0.0, 0.0),
    9: (0.0, -0.00505092, 0.00165957, -0.000377316, 3.79689e-05, -9.77998e-07, -3.88749e-08),
    10: (0.0, 0.000295209, 0.00350586, -0.00104212, 0.00011817, -4.64641e-06, 0.0),
    11: (-0.1777, -0.00127375, 0.00469866, -0.000960099, 6.45876e-05, 0.0, 0.0),
    12: (-4.4232, 0.000396826, 8.18354e-05, 2.41344e-05, -2.3396e-06, 0.0, 0.0),
    13: (0.0, -0.0103884, 0.00027723, 9.85697e-06, 2.84958e-06, -7.39971e-07, 3.0279e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.071, 1.83, 1.51633),  # 1
    (2.684, 0.79, None),
    (7.116, 1.61, 1.6379),
    (5.688, 0.26, None),
    (0.0, 0.69, None),  # 5
    (74.662, 3.0, 1.72916),
    (-5.303, 0.1, None),
    (4.357, 2.21, 1.535),
    (-9.799, 0.1, None),
    (-18.239, 0.75, 1.6379),  # 10
    (4.183, 1.46, None),
    (3.388, 2.19, 1.535),
    (5.256, 0.42, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.075475, None),  # 15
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
