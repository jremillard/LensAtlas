"""Miniature camera lens, 3 elements, 2.03 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (5.2716, 0.096435, -1.7845, 9.1006, -27.98, 49.739, -48.503, 19.754),
    3: (21.445, -0.085606, -1.1697, 5.6335, -14.317, 18.812, -12.536, 3.4738),
    4: (-2.7651, -0.40297, -2.7, 13.469, -26.854, 27.396, -13.331, 2.2864),
    5: (-0.873, 0.11702, -1.1433, 4.3132, -6.7759, 5.696, -2.4892, 0.43684),
    6: (-8.3705, 0.11936, -0.049267, 0.0048564, -0.0024469, 0.0057198, -0.0025052, 0.0),
    7: (-144.26, 0.080378, -0.11089, 0.15919, -0.10604, 0.029266, -0.0029198, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.006, None),  # 1
    (2.92, 0.641, 1.5245),
    (-4.773, 0.447, None),
    (-0.404, 0.246, 1.5245),
    (-0.849, 0.031, None),  # 5
    (0.737, 1.279, 1.5245),
    (-13.899, 0.438, None),
    (0.0, 0.21, 1.508),
    (0.0, 0.5, None),  # 9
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
