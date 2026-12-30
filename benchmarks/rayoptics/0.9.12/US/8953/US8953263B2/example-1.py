"""Miniature camera lens, 4 elements, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.53, 0.0276, 0.0118, -0.0034, 0.00198),
    2: (1.0, 0.117, -0.0992, 0.0631, -0.019),
    3: (0.875, -0.192, -0.281, -2.03, 5.97),
    4: (-1.0, -0.352, 0.0251, -1.36, 0.24),
    5: (-0.875, -0.177, 0.00835, -0.0247, -0.425),
    6: (-0.767, 0.128, -0.0452, -0.0763, 0.06),
    7: (-1.0, 0.676, -0.858, 0.41, -0.0223),
    8: (-1.0, 0.03, -0.0682, 0.0183, -0.00217),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.568, 0.802, 1.531),  # 1
    (24.305, 0.488, None),
    (40.0, 0.532, 1.531),
    (-3.047, 0.238, None),
    (-20.623, 0.759, 1.851),  # 5
    (-0.95, 0.281, None),
    (-0.553, 0.4, 1.585),
    (59822.7, 0.2, None),
    (0.0, 0.1, 1.517),
    (0.0, 0.2, None),  # 10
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
