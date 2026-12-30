"""Miniature camera lens, 3 elements, 3.47 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.004587, 0.0029663, -0.0012412, -0.00094981),
    2: (0.0, -0.011631, 0.15359, -0.35362, 0.22705),
    4: (0.0, -0.12407, 0.087272, -0.30646, 0.23712),
    5: (0.0, 0.027864, 0.064946, -0.13857, 0.11579),
    6: (-0.86199, 0.36196, 0.16987, -0.10315, 0.081031),
    7: (-0.82587, 0.15173, 0.072208, -0.028908, 0.0074165),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.928, 1.028, 1.53048),  # 1
    (2.31, 0.478, None),
    (0.0, 0.3, None),
    (8.421, 1.304, 1.53048),
    (-1.151, 0.655, None),  # 5
    (-0.468, 0.72, 1.5834),
    (-0.694, 0.3, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.6153783, None),  # 9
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
