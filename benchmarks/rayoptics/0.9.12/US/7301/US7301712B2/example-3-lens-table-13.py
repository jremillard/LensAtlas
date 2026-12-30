"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (17.3876, -0.13148, 0.18184, -0.75355, 0.56174),
    3: (-3.7592, -0.12454, 0.003701, 0.00082207, -0.0059303),
    4: (0.0, 0.048721, -0.068012, 0.039588, -0.0044794),
    5: (-7.7969, 0.0039472, 0.045689, -0.043324, 0.015076),
    6: (0.0, -0.12224, 0.10558, -0.039962, 0.0020606),
    7: (-72.0657, -0.035925, 0.018804, -0.00048241, -0.0019351),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-28.9244, 1.4906, 1.717),
    (-0.8215, 0.1, None),
    (-7.1595, 0.6, 1.84666),
    (0.9897, 0.4137, None),  # 5
    (3.7363, 0.8851, 1.52542),
    (-5.0481, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.401, None),  # 9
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
