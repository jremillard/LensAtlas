"""Camera lens, 3 elements, 3.8 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.914977, 0.067813, -0.10197, 0.091784, -0.028052),
    5: (-3.289778, -0.010446, 0.012025, -0.0032957, 0.0031987),
    6: (-1.0, -0.066725, -0.00013403, -0.00081653, -0.0010059),
    7: (-1.943849, -0.040313, -0.00025911, -0.0011559, 0.00015674),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (2.0, 1.0, 1.50914),
    (-7.09, 0.44, None),
    (-0.992, 0.97, 1.50914),
    (-1.704, 0.1, None),  # 5
    (1.982, 1.04, 1.50914),
    (2.536, 0.56, None),
    (0.0, 0.45, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.5157792, None),  # 11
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
