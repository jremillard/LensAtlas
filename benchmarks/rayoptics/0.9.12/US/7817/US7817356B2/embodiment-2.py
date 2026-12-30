"""Miniature camera lens, 4 elements, 4.608 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.682206496, -0.001627847, -0.009741218, -0.032307182, 0.032152198, -0.0289326),
    2: (4.757370151, -0.033646083, -0.019618745, 0.004921846, 0.000526094, -0.004463948),
    3: (0.0, -0.086578993, 0.006468577, 0.021496861, -0.011107713, 0.005771619),
    4: (-2.569976541, -0.020735684, 0.023323707, 0.000750926, -0.001260885, 0.000512636),
    5: (0.0, 0.01980879, -0.025761187, 0.003654112, 0.002072957, -0.000706273),
    6: (-0.488011208, 0.117400853, -0.055833701, 0.018857554, -0.002975043, 0.000332599),
    7: (-9.602261993, -0.070776493, -0.003651571, 0.004563243, -0.000519578, -1.17693e-05),
    8: (-3.325766149, -0.078686195, 0.020520578, -0.004194509, 0.00049494, -2.6369e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.416, 0.908, 1.53116),  # 1
    (-3.359, 0.1, None),
    (-14.406, 0.4, 1.58547),
    (2.444, 0.862, None),
    (-5.781, 1.155, 1.53116),  # 5
    (-1.357, 0.154, None),
    (1.556, 0.4, 1.53116),
    (0.781, 0.65, None),
    (0.0, 0.35, 1.5168),
    (0.0, 0.92, None),  # 10
    (0.0, 0.000957, None),  # 11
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
