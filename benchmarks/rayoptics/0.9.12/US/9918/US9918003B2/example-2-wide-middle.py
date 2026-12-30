"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-4.55173, 0.00104524, 5.22673e-05),
    2: (1.07655, -0.00268944, 0.00017636),
    3: (-5.98889, -0.00772514, 0.000493606),
    4: (-6.75596, -0.00498007, 0.000507961),
    6: (-78.9069, -0.0026985, 0.000352609),
    7: (-22.7576, 0.00142455, -1.01831e-05),
    8: (-33.3768, 0.00450455, -0.000218686),
    9: (-0.0268795, -0.000295824, 0.000105748),
    10: (-2.20833, 0.00337019, 3.11853e-05),
    11: (1.71227, -4.49146e-05, 0.000117908),
    12: (0.570869, -0.00354385, 0.000246582),
    13: (-1.78719, -0.000783362, 0.000359345),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.207, 1.3, 1.72916),  # 1
    (4.0, 1.95, None),
    (7.876, 1.4, 1.5924),
    (4.755, 0.97, None),
    (0.0, 0.2, None),  # 5
    (11.962, 0.8, 1.80518),
    (5.782, 0.2, None),
    (7.462, 1.2, 1.64),
    (-5.083, 1.35, None),
    (4.011, 1.8, 1.5924),  # 10
    (7.357, 1.28, None),
    (12.505, 1.0, 1.84666),
    (5.927, 4.543977, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
