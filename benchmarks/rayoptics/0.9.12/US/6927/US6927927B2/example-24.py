"""Miniature camera lens, 2 elements, 3.709 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.6855, 0.32658, -0.20012, 0.17345, -0.048587),
    3: (0.0, 0.036697, 0.29674, -0.4359, 0.53792),
    4: (0.0, -0.095066, -0.026867, 0.034964, -0.021189),
    5: (0.0, -0.053454, -0.0064541, 0.003737, -0.001134),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (1.255, 0.814, 1.53048),
    (2.193, 1.013, None),
    (3.601, 1.078, 1.53048),
    (3.769, 0.3, None),  # 5
    (0.0, 0.5, 1.5168),
    (0.0, 0.5398077, None),  # 7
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
