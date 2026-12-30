"""Miniature camera lens, 6 elements, 3.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.016, -0.00043052, -0.0073932, 0.073752, -0.26505, 0.52539, -0.63062, 0.45222, -0.17888, 0.029742),
    2: (-66.495, -0.09838, 0.39997, -0.91438, 1.3617, -1.2359, 0.46609, 0.20912, -0.27512, 0.079185),
    4: (-6.3242, -0.16963, 0.53226, -0.74253, -0.44412, 4.7578, -10.661, 12.335, -7.479, 1.8849),
    5: (-1.5955, -0.088498, 0.26101, -0.05472, -1.8327, 7.8527, -17.784, 24.387, -19.091, 6.627),
    6: (-67.7725, -0.092971, -0.074478, 0.94182, -7.1317, 28.609, -68.296, 96.284, -74.215, 24.208),
    7: (93.4454, -0.10967, -0.17509, 1.1359, -4.552, 10.631, -15.661, 14.315, -7.3949, 1.6543),
    8: (-7.094, -0.22394, 0.1007, -0.38667, 1.5616, -3.8143, 5.1732, -3.8262, 1.4709, -0.23759),
    9: (64.4104, -0.21033, 0.11027, -0.29045, 0.87556, -1.5037, 1.4842, -0.82164, 0.23677, -0.027683),
    10: (-98.6948, -0.052961, 0.003344, -0.29337, 0.802, -1.061, 0.81688, -0.37702, 0.096452, -0.010423),
    11: (-6.907, -0.12548, 0.2083, -0.42143, 0.54266, -0.39534, 0.16909, -0.042487, 0.0058303, -0.00033818),
    12: (-3.2214, -0.15745, 0.0026133, 0.086724, -0.054984, 0.017064, -0.0031099, 0.00033951, -2.063e-05, 5.3754e-07),
    13: (-10.3623, -0.15865, 0.11543, -0.064941, 0.025831, -0.0071317, 0.0013155, -0.00015392, 1.0361e-05, -3.0615e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5621, 0.777, 1.55),  # 1
    (12.9902, 0.1376, None),
    (0.0, -0.0869, None),
    (4.7473, 0.2, 1.67),
    (2.3114, 0.2817, None),  # 5
    (21.0562, 0.4011, 1.55),
    (-41.5257, 0.2208, None),
    (-12.5424, 0.3, 1.67),
    (-39.8813, 0.2644, None),
    (-4094.5876, 0.6615, 1.55),  # 10
    (-1.2219, 0.2406, None),
    (-3.1151, 0.3154, 1.54),
    (1.449, 0.2398, None),
    (0.0, 0.1099, 1.52),
    (0.0, 0.6274, None),  # 15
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
