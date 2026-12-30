"""Miniature camera lens, 3 elements, 0.98 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.1987, -1.2265, 2.0408, -36.093, 0.0, 0.0, 0.0, 0.0),
    2: (-51.392, -2.158, -11.633, 181.04, 0.0, 0.0, 0.0, 0.0),
    4: (-3.7701, -4.7585, 1.4589, -807.01, 19921.0, -94560.0, 0.0, 0.0),
    5: (-4.944, -11.258, 113.34, -1287.1, 9466.9, -22990.0, 0.0, 0.0),
    6: (-1.0998, -5.0724, 20.963, -54.591, 84.302, -66.919, 21.379, -2.9673),
    7: (-5.2427, -1.6137, 4.3583, -7.5428, 4.4368, 4.093, -3.2659, -1.6683),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.427, 0.265, 1.586),  # 1
    (-1.8, -0.008, None),
    (0.0, 0.256, None),
    (-0.391, 0.212, 1.586),
    (-0.329, 0.025, None),  # 5
    (0.576, 0.2, 1.614),
    (0.403, 0.2, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.268, None),  # 9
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
