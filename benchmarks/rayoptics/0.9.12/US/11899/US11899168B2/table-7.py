"""Miniature camera lens, 3 elements, 4.22 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0421, 0.011, -0.029, -0.241, 1.46, -6.07, 13.9, -18.7, 13.7, -4.16),
    2: (18.8821, -0.414, 0.49, -13.2, 79.7, -239.0, 419.0, -440.0, 259.0, -65.7),
    3: (72.6258, -0.0833, 1.07, -16.1, 93.6, -281.0, 495.0, -511.0, 283.0, -62.6),
    4: (-56.4106, 0.268, 1.52, -15.6, 111.0, -478.0, 1310.0, -2200.0, 2090.0, -856.0),
    5: (-99.0, -1.82, 9.66, -44.8, 143.0, -307.0, 439.0, -398.0, 208.0, -47.3),
    6: (53.6574, -0.418, 0.897, -2.13, 3.4, -3.6, 2.5, -1.09, 0.272, -0.0295),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2983, 0.8149, 1.55),  # 1
    (4.0272, 0.0608, None),
    (9.0244, 0.2532, 1.65),
    (9.478, 1.396, None),
    (-1.7714, 0.5902, 1.54),  # 5
    (10.8914, 0.275, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2998, None),  # 8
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
