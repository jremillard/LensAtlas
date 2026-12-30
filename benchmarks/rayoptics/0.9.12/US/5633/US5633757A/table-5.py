"""Projection lens for a television tube, 85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.35068, -1.8379e-07, -4.7515e-10, 6.4348e-14, 1.5099e-17),
    2: (3.28379, -4.1059e-07, -3.9179e-10, 6.7282e-14, 4.637e-18),
    7: (-9.75709, 6.4591e-07, 1.7801e-11, 1.1137e-12, -5.4687e-16),
    8: (10.06411, 1.9537e-06, 6.5521e-10, 8.4533e-13, -2.259e-16),
    9: (0.31927, -1.9883e-06, 2.417e-09, -1.6435e-12, 6.3355e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.5517, 6.3, 1.4915),  # 1
    (105.27984, 20.172, None),
    (0.0, 12.0, None),
    (71.0, 25.888, 1.603),
    (-95.0, 3.6, 1.81965),  # 5
    (-154.15415, 11.132, None),
    (-389.26313, 7.422, 1.4915),
    (-129.66159, 34.146, None),
    (-45.0, 3.3, 1.5),
    (-48.0, 8.5, 1.435),  # 10
    (0.0, 13.0, 1.563),
    (-350.0, -0.35, None),  # 12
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
