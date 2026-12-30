"""Miniature camera lens, 6 elements, 3.89 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.76748, 0.031229, 0.0078749, 0.048847, -0.12789, 0.15044, -0.07428, 0.0057099),
    3: (55.237, -0.15139, 0.23028, 0.084627, -0.97168, 1.4931, -0.99187, 0.24575),
    4: (72.599, -0.18594, 0.56162, -1.2003, 2.0632, -2.646, 2.0613, -0.68358),
    5: (-22.6, 0.059963, 0.18856, -0.71009, 1.535, -2.0114, 1.4146, -0.3677),
    6: (60.784, -0.17569, 0.57608, -3.2005, 8.763, -14.077, 11.905, -4.0138),
    7: (89.387, -0.20589, 0.5206, -1.6852, 3.1348, -3.4951, 2.176, -0.52271),
    8: (-31.525, -0.33717, 0.5509, -0.78658, 0.61623, -0.10266, -0.11842, 0.045574),
    9: (-99.0, -0.12782, -0.090521, 0.3589, -0.62035, 0.5472, -0.22801, 0.035562),
    10: (20.527, -0.17067, 0.1812, -0.18128, 0.10611, -0.061093, 0.025067, -0.0039484),
    11: (-4.3353, -0.080048, 0.052174, 0.085279, -0.1195, 0.055439, -0.011123, 0.00081699),
    12: (-0.67832, 0.068757, -0.010224, 0.00055653, 0.0022163, -0.00082593, 0.00011479, -5.6021e-06),
    13: (-92.373, -0.023973, -0.0040206, 0.0037648, -0.001624, 0.0003544, -3.5993e-05, 1.3677e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.423, None),  # 1
    (1.452, 0.7, 1.54),
    (8.755, 0.034, None),
    (8.602, 0.22, 1.66),
    (3.099, 0.305, None),  # 5
    (-58.484, 0.22, 1.66),
    (38.124, 0.18, None),
    (6.447, 0.383, 1.54),
    (3.504, 0.249, None),
    (8.105, 0.561, 1.54),  # 10
    (-1.417, 0.482, None),
    (-1.464, 0.301, 1.54),
    (5.95, 0.308, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.428, None),  # 15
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
