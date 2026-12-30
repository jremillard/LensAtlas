"""Infrared lens, 4 elements, 1.699 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.27466, -0.39893, 7.8566, -84.021, 444.13, -1266.8, 1610.4),
    4: (63.662, 0.001688, -3.6812, 5.743, 17.782, -259.29, 460.95),
    5: (1.8161, -0.51411, 8.8049, -158.82, 1120.6, -3879.5, 5107.2),
    6: (-0.65277, -0.12423, 1.7319, -10.121, 29.003, -1.6899, -26.775),
    7: (-0.4043, -0.4916, 7.9295, -42.593, 120.38, -162.4, 91.947),
    8: (0.043858, 0.12077, -1.2569, 2.5537, -2.1306, -0.28484, 1.2878),
    9: (-22.341, -0.044897, -0.57529, 0.72495, -0.35764, 0.084731, -0.0084494),
    10: (-181.95, 0.16967, -1.0082, 1.3741, -0.91495, 0.29871, -0.037882),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.054, None),  # 1
    (0.0, -0.054, None),
    (0.927, 0.397, 1.5275),
    (4.238, 0.251, None),
    (-1.712, 0.33, 1.6157),  # 5
    (-0.76, 0.246, None),
    (-0.627, 0.43, 1.5275),
    (-1.03, 0.03, None),
    (2.628, 0.465, 1.5275),
    (2.938, 0.278, None),  # 10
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
