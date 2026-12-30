"""Miniature camera lens, 5 elements, 3.6 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.055933, -0.023605, 0.0034705, -0.018004, 0.0, 0.0),
    3: (0.0, -0.01741, -0.012926, -0.040911, 0.035769, 0.0, 0.0),
    4: (0.0, -0.095488, 0.038869, -0.050329, -0.01351, 0.0, 0.0),
    5: (0.0, -0.2128, 0.14835, -0.095895, -0.032732, 0.0, 0.0),
    6: (0.0, -0.09864, 0.055897, 0.056651, -0.086393, 0.0, 0.0),
    7: (0.0, -0.055907, -0.020992, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.10341, 0.11409, -0.077735, 0.0045531, 0.0, 0.0),
    9: (-3.412, -0.12268, 0.11008, -0.039229, 0.0091334, -0.0010241, 0.0),
    10: (0.0, -0.024247, -0.0029637, 0.0038644, -0.00039685, -6.1814e-05, 0.0),
    11: (-4.9874, -0.075804, 0.034728, -0.011776, 0.0023755, -0.00024491, 9.3841e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-137.814, 0.699, 1.531),
    (-2.158, 0.227, None),
    (5.129, 0.4, 1.632),
    (1.711, 0.111, None),  # 5
    (2.786, 0.756, 1.531),
    (14.853, 0.479, None),
    (-4.706, 0.781, 1.531),
    (-0.758, 0.04, None),
    (40.997, 0.546, 1.531),  # 10
    (0.81, 0.411, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.84, None),  # 13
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
