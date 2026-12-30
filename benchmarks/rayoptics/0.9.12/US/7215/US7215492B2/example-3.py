"""Miniature camera lens, 4 elements, 4.67 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.8342, -0.022332, 0.0083721, -0.016592, 0.0, 0.0),
    2: (-9.557, -0.010911, 0.014357, 0.0, 0.0, 0.0),
    3: (-50.0, -0.10136, 0.036593, -0.0059456, 0.0, 0.0),
    4: (-12.642, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (26.976, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.635, -0.034754, 0.02109, -0.0039744, 0.00060216, 0.000192),
    7: (-7.1983, -0.095595, 0.019504, -0.0020038, -6.3429e-05, 3.3331e-05),
    8: (-4.9565, -0.054969, 0.010079, -0.0014012, 0.00010312, -3.2856e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.448, 0.71, 1.6935),  # 1
    (12.6, 0.3, None),
    (-32.118, 0.6, 1.583),
    (2.641, 0.27, None),
    (9.147, 1.08, 1.5318),  # 5
    (-2.862, 0.67, None),
    (2.253, 0.75, 1.583),
    (1.437, 0.6, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.603455, None),  # 10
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
