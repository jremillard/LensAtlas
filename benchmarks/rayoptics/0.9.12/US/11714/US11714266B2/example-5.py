"""Dot projector lens, 3 lenses, 4.15 mm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.6881, 0.25726, 1.678, -16.926, 82.251, -233.88, 358.22, -228.47),
    2: (0.0, 1.1223, 5.724, -98.574, 1564.8, -12401.0, 48386.0, -71410.0),
    3: (-17.6923, 0.92603, -0.83332, -16.711, 43.27, -35.833, 1.5093, 6.8988),
    4: (-3.2087, 1.5415, -2.1816, -9.3646, 143.28, -1779.0, 9638.5, -17981.0),
    6: (-0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9758, 0.7451, 1.63),  # 1
    (1.7548, 0.5368, None),
    (100.0, 0.28, 1.63),
    (1.0317, 0.9745, None),
    (-2.2004, 0.4935, 1.79),  # 5
    (-1.0686, -0.3, None),
    (0.0, 700.0, None),  # 7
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
