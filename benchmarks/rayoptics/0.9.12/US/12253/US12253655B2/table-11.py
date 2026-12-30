"""Miniature camera lens, 5 elements, 7.12 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.836, 0.03403, -0.00462, 0.01429, -0.02461, 0.02814, -0.02067, 0.00926, -0.0023, 0.00024),
    2: (-99.0, -0.1033, 0.2171, -0.1575, -0.08539, 0.2858, -0.2752, 0.1394, -0.03746, 0.00423),
    3: (-14.72, -0.1602, 0.3275, -0.07152, -0.6963, 1.386, -1.339, 0.7339, -0.2187, 0.02763),
    4: (-3.497, -0.05053, 0.1691, 0.00728, -0.3005, 0.03859, 0.9784, -1.562, 1.005, -0.2427),
    5: (-2.347, -0.02593, 0.03578, 0.00629, -0.2847, 0.8831, -1.465, 1.311, -0.5899, 0.1039),
    6: (-99.0, 0.02564, 0.04207, 0.01071, -0.1457, 0.3336, -0.459, 0.3544, -0.1389, 0.02144),
    7: (-0.2986, -0.02067, 0.04781, -0.1185, 0.203, -0.2174, 0.1472, -0.06125, 0.01416, -0.00138),
    8: (-1.913, 0.0391, 0.00669, -0.2199, 0.3529, -0.2799, 0.1314, -0.03727, 0.00594, -0.00041),
    9: (-2.099, 0.2205, -0.1752, -0.1833, 0.4162, -0.3269, 0.14, -0.03467, 0.00467, -0.00027),
    10: (-1.624, 0.147, -0.1433, 0.02892, 0.03789, -0.03305, 0.01227, -0.00248, 0.00027, -1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.838, 1.194, 1.54),  # 1
    (-30.912, 0.1, None),
    (13.82, 0.25, 1.66),
    (3.039, 1.454, None),
    (-3.717, 0.286, 1.54),  # 5
    (-13.602, 1.04, None),
    (-4.206, 0.673, 1.66),
    (-2.223, 0.181, None),
    (-1.858, 0.402, 1.54),
    (-4.295, 0.365, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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
