"""Wide-angle lens, 6 elements, 1.46 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-54.6717, 0.29778, -0.33869, 0.28282, -0.1655, 0.067122, -0.018373, 0.0032248, -0.00032693, 1.4534e-05),
    2: (6.8343, 0.79614, -1.6992, 4.4946, -10.564, 18.18, -20.649, 14.522, -5.6813, 0.93434),
    3: (0.22, 0.03895, -0.24585, 1.2941, -3.1844, 2.5324, 6.0904, -18.558, 18.283, -6.2922),
    4: (1.243, 0.10826, -0.42339, 6.4031, -46.621, 209.88, -591.72, 992.88, -901.04, 341.06),
    6: (-5.9122, 0.05561, -1.9412, 39.733, -511.11, 3908.7, -18209.0, 50015.0, -73501.0, 43339.0),
    7: (3.0543, -0.20987, 0.71653, -6.9972, 49.199, -242.2, 775.42, -1540.4, 1712.7, -816.57),
    8: (37.9475, -0.84987, 2.6091, -14.422, 62.511, -191.3, 384.42, -474.1, 314.59, -79.727),
    9: (-34.3592, -0.4027, 0.58511, -0.66877, 0.63497, -0.83348, 1.3316, -1.3326, 0.67837, -0.13678),
    10: (-53.3381, -0.22738, 0.25496, 0.16647, -1.0491, 1.6492, -1.3589, 0.6294, -0.15412, 0.01537),
    11: (-0.079, -0.47977, 1.4689, -2.8478, 3.79, -3.304, 1.8527, -0.6417, 0.12467, -0.010384),
    12: (-3.8787, -0.033484, -0.24059, 0.28178, -0.15852, 0.05251, -0.010968, 0.0014531, -0.0001132, 3.9607e-06),
    13: (-2.1124, -0.22081, 0.094438, -0.021991, 0.0033034, -0.00080065, 0.00023768, -4.0923e-05, 3.4847e-06, -1.1626e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2214, 0.264, 1.55),  # 1
    (3.2794, 0.7607, None),
    (1.4889, 0.3396, 1.68),
    (1.9171, 0.3691, None),
    (0.0, 0.01, None),  # 5
    (2.6109, 0.6667, 1.55),
    (-1.6125, 0.2539, None),
    (-5.0227, 0.3148, 1.68),
    (1.8924, 0.0366, None),
    (2.9394, 0.9852, 1.55),  # 10
    (-1.6077, 0.2638, None),
    (0.7115, 0.3439, 1.55),
    (0.654, 0.5917, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3291, None),  # 15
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
