"""Miniature camera lens, 3 elements, 3.93 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-6.4807, 0.0, -0.28445, 0.0, 0.11775, 0.0, 0.0075968, 0.0, 0.0058657),
    4: (-2.7374, 0.0, -0.18745, 0.0, 0.10618, 0.0, -0.062715, 0.0, 0.017418),
    5: (-9.4898, 0.0037926, 0.028421, -0.028333, -0.001232, 0.011369, 0.0001, -0.0031926, 0.00076681),
    6: (-1.9217, 0.043276, -0.13535, 0.026563, 0.037721, -0.014707, -0.0072, 0.0058518, -0.001087),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9263, 1.3, 1.48749),  # 1
    (27.7528, 0.95, None),
    (-1.3101, 0.9, 1.50869),
    (-1.3128, 0.1, None),
    (1.928, 0.85, 1.50869),  # 5
    (2.198, 1.71, None),
    (0.0, 0.7, 1.5168),
    (0.0, -0.004158, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
