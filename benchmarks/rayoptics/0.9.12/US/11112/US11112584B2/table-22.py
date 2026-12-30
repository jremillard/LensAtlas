"""Miniature camera lens, 6 elements, 5.06 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.2543, 0.41717, -0.60067, 1.2599, -1.9951, 1.8296, -0.0077028, -1.8443, 1.7291, -0.52854),
    2: (-15.2666, -0.059655, 0.27232, -1.2239, 4.6969, -11.055, 15.439, -12.025, 4.3081, -0.33573),
    3: (99.0, -0.12353, 0.36574, 0.1459, -1.3252, -1.5091, 18.089, -44.707, 49.102, -20.91),
    4: (2.0354, -0.063821, 1.0515, -7.1235, 55.551, -281.61, 903.13, -1773.0, 1948.0, -917.98),
    5: (53.1635, -0.18209, 0.11182, 1.0745, -6.022, 22.437, -52.286, 72.002, -53.637, 16.693),
    6: (-92.0267, -0.16379, 0.31747, -1.0578, 4.8708, -14.195, 26.716, -31.583, 21.015, -5.9458),
    7: (99.0, -0.027408, -0.29761, 0.7689, -1.2213, 1.2513, -0.79572, 0.30494, -0.065033, 0.0059492),
    8: (-0.5739, 0.26276, -0.98409, 1.5378, -1.3784, 0.71957, -0.20894, 0.029089, -0.00081963, -0.00013367),
    9: (-1.2418, 0.49769, -1.3721, 1.9959, -1.7227, 0.87954, -0.25303, 0.034679, -0.00064198, -0.00022244),
    10: (-46.5903, 0.063602, 0.018188, -0.18516, 0.21909, -0.13645, 0.050673, -0.011161, 0.00134, -6.738e-05),
    11: (-4.2624, -0.11784, 0.51569, -0.87572, 0.76184, -0.39164, 0.12349, -0.023455, 0.0024649, -0.00011022),
    12: (48.5856, -0.12752, 0.26005, -0.34008, 0.23942, -0.099926, 0.025752, -0.0040507, 0.00035801, -1.3649e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.238, 0.6574, 1.55),  # 1
    (5.4104, 0.1687, None),
    (10.3241, 0.22, 1.67),
    (2.5335, 0.2809, None),
    (24.2303, 0.26, 1.55),  # 5
    (33.0155, 0.6836, None),
    (-26.2689, 0.6044, 1.64),
    (-3.6074, 0.1177, None),
    (-1.9051, 0.24, 1.55),
    (-3.8015, 0.3172, None),  # 10
    (-3.3248, 0.33, 1.54),
    (403.6178, 0.0915, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5485, None),  # 14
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
