"""Miniature camera lens, 3 elements, 3.11 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.673941, 0.0254618, -0.0362565, 0.0866766, -0.253919, 0.0),
    2: (0.0, -0.0613822, -0.0682301, -0.288409, 0.349835, 0.0),
    4: (-3.19395, -0.521502, -0.187624, 3.67504, -4.60036, 0.0),
    5: (-0.166409, 0.0931825, -0.202489, 1.60997, -1.01596, 0.0),
    6: (-10.1617, -0.112751, 0.0441318, -0.00455468, 0.0, 0.0),
    7: (-5.91751, -0.0805381, 0.0149231, -0.00423526, 6.08206e-05, 0.000150384),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2883, 0.529, 1.543),  # 1
    (7.4726, 0.039, None),
    (0.0, 0.517, None),
    (-0.84, 0.35, 1.543),
    (-1.02458, 0.409, None),  # 5
    (2.31374, 0.722, 1.543),
    (1.92126, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.532, None),  # 9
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
