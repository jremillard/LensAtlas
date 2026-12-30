"""Endoscope objective, 8 elements, 0.702 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.035  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0716898, -0.0689122, 0.00574472, 0.0204598),
    6: (-0.130259, 0.0531045, -0.0689122, 0.0212911, -0.00279626),
    18: (0.0, -0.00409946, 0.0610747, -0.0368003, 0.00079625),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.335196, 1.883),  # 1
    (1.00847, 0.469274, None),
    (1.73184, 0.470085, 1.9591),
    (2.91464, 0.351955, None),
    (-11.88457, 1.005587, 1.5163),  # 5
    (1.82961, 0.52514, None),
    (-1.64469, 0.883901, 1.816),
    (-1.81306, 0.111732, None),
    (0.0, 0.209578, None),
    (14.52514, 0.782119, 1.816),  # 10
    (-5.0098, 0.111732, None),
    (4.00733, 1.428177, 1.816),
    (-2.27022, 0.391061, 1.9591),
    (-12.63447, 0.111732, None),
    (0.0, 0.670391, 1.5163),  # 15
    (0.0, 0.111732, None),
    (8.45282, 1.184413, 1.8061),
    (-21.83998, 0.52514, None),
    (0.0, 0.636872, 1.5163),
    (0.0, 0.558659, 1.5163),  # 20
    (0.0, -0.0187, None),  # 21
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
