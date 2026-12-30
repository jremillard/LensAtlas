"""Miniature camera lens, 3 elements, 1.73 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.150074, -0.79234, -5.66877, 34.2366, -60.3003, -6.88757, 0.0),
    2: (0.0, 0.166049, -13.419, 104.907, -439.544, 2.97229e-05, 0.0, 0.0),
    4: (-1.0, 0.0272324, 2.37969, -22.7972, 82.3648, 2.95737e-05, 0.0, 0.0),
    5: (-1.0, -0.444818, 2.6485, -15.6963, 36.3029, -25.7814, -0.760273, 0.0),
    7: (-17.9356, -0.0982562, -1.2704, 1.98691, 9.51324, -50.0195, -10.4396, 162.333),
    8: (-1.0, -1.67723, 4.93515, -11.9649, 17.0356, -13.9618, 6.02624, 3.0288),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.741225, 0.25, 1.634),  # 1
    (0.430688, 0.254, None),
    (0.0, -0.012, None),
    (1.543441, 0.858, 1.544),
    (-0.592594, -0.018, None),  # 5
    (0.0, 0.062, None),
    (1.14814, 0.25, 1.64),
    (0.597352, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.449, None),  # 10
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
