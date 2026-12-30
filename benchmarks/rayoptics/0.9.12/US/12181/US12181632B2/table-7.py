"""Miniature camera lens, 5 elements, 3.05 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 0.697393, -4.04942, 12.1039, -14.8109),
    2: (-0.446, -2.44974, 13.2387, -52.6907, 88.0575),
    3: (-0.849, 0.150537, -0.316171, -0.194175, 0.567611),
    4: (-1.0, -0.0155, 0.150869, -0.0971847, 0.0292929),
    5: (1.0, -0.038353, 0.0175608, 0.00733551, -0.000955173),
    6: (-0.775, -0.0509376, 0.00719078, 0.000225883, -0.000149326),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.258, 0.087, 1.5),  # 1
    (0.605, 1.616, 1.69),
    (-0.647, 0.157, 1.5),
    (-3.195, 0.844, None),
    (-2.53, 0.3, 1.51),  # 5
    (3.501, 0.346, None),
    (0.0, 0.05, 1.47),
    (0.0, 0.0, None),  # 8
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
