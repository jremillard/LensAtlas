"""Miniature camera lens, 4 elements, 4.477 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-22.9271, 0.212657, -0.497671, 0.576067, -0.596599),
    3: (-0.922112, -0.185746, 0.060955, -0.0836343, 0.00544753),
    4: (-0.767404, -0.0404114, 0.562222, -0.651192, 0.362743),
    5: (-26.0203, -0.11297, 0.230159, -0.135806, 0.0344147),
    6: (8.72949, 0.0884236, -0.154275, 0.112406, -0.0415953),
    7: (-20.1151, 0.052831, -0.056275, 0.0183877, -0.00296462),
    8: (-0.98208, -0.020881, 0.00349537, -0.000320603, 1.22336e-05),
    9: (-45.6042, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.197, 1.06, 1.5247),
    (-1.513, 0.3, None),
    (-0.776, 0.7, 1.58306),
    (-2.82, 0.24, None),  # 5
    (-3.474, 0.7, 1.5247),
    (-3.335, 0.1, None),
    (2.675, 1.13, 1.5247),
    (4.125, 1.71, None),  # 9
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
