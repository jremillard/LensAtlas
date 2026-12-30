"""Miniature camera lens, 5 elements, 2.954 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.37084, 0.047596, 1.0306, -5.8738, 21.133, -45.409, 56.652, 0.0, 0.0, 0.0),
    4: (4.5387, 0.010291, 3.3694, -22.397, 58.509, 65.7, -329.06, 0.0, 0.0, 0.0),
    5: (-147.55, 0.0077521, -0.57401, 0.96302, -0.70437, 0.098465, -0.01602, 0.064661, 0.06175, -0.044763),
    8: (-12.524, -0.061843, -0.060965, 0.043801, -0.0040477, -0.0084558, 0.0023313, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.881, 0.28, 1.52),  # 1
    (0.0, 0.3, 1.52),
    (0.0, 0.08, 1.57),
    (1.642, 0.874, None),
    (3.496, 0.108, 1.57),  # 5
    (0.0, 0.5, 1.52),
    (0.0, 0.175, 1.57),
    (2.298, 0.401, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.002, None),  # 10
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
