"""Miniature camera lens, 2 elements, 3.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-28.34, 0.0047168, -0.005541, 3.0989e-06, 5.7558e-07),
    3: (-2.4276, -0.044337, -0.00024288, -8.3349e-07, -2.3121e-09),
    4: (-1.4247, 0.018005, 9.8555e-05, 3.5042e-07, 1.0007e-09),
    5: (-1.6372, 0.039521, 0.00052552, 2.5703e-05, 3.126e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (4.5248, 2.46558, 1.53105),
    (-1.4766, 1.03908, None),
    (-0.5828, 1.10729, 1.53105),
    (-0.8074, 0.0, None),  # 5
    (0.0, 0.3, 1.51633),
    (0.0, 1.03326, None),  # 7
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
