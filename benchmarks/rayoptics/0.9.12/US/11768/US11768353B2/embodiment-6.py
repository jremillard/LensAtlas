"""Miniature camera lens, 4 elements, 2.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.2635, -0.063505, 0.58543, -9.3963, 81.346, -433.03, 1426.9, -2833.1, 3101.2, -1436.7),
    3: (99.0, -0.23233, 1.0021, -8.9911, 51.07, -189.62, 451.98, -658.33, 528.97, -178.45),
    4: (-98.1336, -0.70028, 2.8386, -11.78, 26.689, -8.2783, -108.88, 281.61, -302.19, 124.88),
    5: (4.405, -0.84068, 3.3115, -12.372, 33.689, -65.645, 91.736, -86.887, 49.499, -12.709),
    6: (99.0, -0.33368, 0.41544, 1.359, -12.652, 46.138, -99.497, 127.46, -88.556, 25.562),
    7: (-1.0407, 0.68822, -2.5701, 8.9248, -22.867, 40.242, -46.791, 33.993, -13.838, 2.3928),
    8: (99.0, -0.58632, 1.102, -1.3159, 0.83695, -0.12201, -0.1679, 0.11018, -0.027335, 0.0025404),
    9: (-5.3765, -0.28967, 0.40352, -0.41097, 0.27599, -0.12184, 0.034865, -0.0061823, 0.00061044, -2.5259e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0792, None),  # 1
    (1.7024, 0.7322, 1.55),
    (300.0, 0.2992, None),
    (6.8416, 0.2381, 1.67),
    (2.4218, 0.2427, None),  # 5
    (500.0, 0.7956, 1.55),
    (-0.6756, 0.03, None),
    (150.0, 0.4138, 1.55),
    (0.6771, 0.5198, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.3479, None),  # 11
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
