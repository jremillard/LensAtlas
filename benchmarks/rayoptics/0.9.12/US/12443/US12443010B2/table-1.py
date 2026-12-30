"""Wide-angle lens, 7 elements, 1.517 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0077679, 0.00057406, 0.00010166, 4.9333e-06, -3.3705e-07),
    6: (-5.2609, -0.00022839, -0.0023626, 0.0017896, -0.00043271, 8.712e-05),
    10: (0.0, 0.0017843, -0.0036582, 0.0047222, -0.0019787, 0.0001554),
    11: (0.0, -0.069696, 0.027876, -0.015212, 0.0054528, -0.0017209),
    12: (0.0, -0.030812, 0.01073, -0.0027698, 0.0005193, -2.0319e-05),
    13: (-6.8067, -0.0044136, 0.00077472, -0.00038967, 7.9255e-05, -8.9638e-06),
    14: (0.0, 0.0020513, -0.00017451, -3.3349e-05, 2.0447e-06, 3.5016e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.2, 1.0, 1.77),  # 1
    (3.8, 2.92, None),
    (19.3, 0.5, 1.77),
    (2.4, 1.3, None),
    (-25.9, 0.85, 1.54),  # 5
    (4.5, 0.4, None),
    (4.7, 2.4, 1.92),
    (-23.4, 0.244, None),
    (0.0, 0.174, None),
    (4.4, 2.1, 1.54),  # 10
    (-1.8, 0.58, 1.64),
    (10.0, 0.558, None),
    (3.3, 2.5, 1.59),
    (-4.7, 0.1, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.5, None),
    (0.0, 0.4, 1.52),
    (0.0, 2.255473, None),  # 18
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
