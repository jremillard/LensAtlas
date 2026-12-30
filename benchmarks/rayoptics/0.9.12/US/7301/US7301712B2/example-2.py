"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-81.2346, -0.16822, 0.25291, -0.79239, 0.72511),
    3: (-3.4464, -0.11481, 0.014273, -0.0019287, -0.0027564),
    4: (0.0, -0.032122, -0.001409, 0.0012145, 0.0022021),
    5: (-5.3622, 0.012231, 0.0059299, -0.013334, 0.0047568),
    6: (0.0, -0.064796, 0.07854, -0.027986, 0.0028273),
    7: (-2.5423, -0.027889, -0.0019066, 0.0088761, -0.0020576),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-5.7501, 1.5214, 1.64),
    (-0.8591, 0.1, None),
    (9.57, 0.6, 1.71736),
    (0.8679, 0.6846, None),  # 5
    (66.8603, 1.2746, 1.52542),
    (-1.9604, 0.2, None),
    (0.0, 2.0, 1.51633),
    (0.0, 0.1502, None),  # 9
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
