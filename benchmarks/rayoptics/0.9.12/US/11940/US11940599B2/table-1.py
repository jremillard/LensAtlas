"""Camera lens, 6 elements, 13 mm, f/2.955. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.3, -3.52e-16, 1.62e-15, -2.87e-15, 2.64e-15, -1.41e-15, 4.53e-16, -8.61e-17, 8.91e-18, -3.86e-19),
    5: (-1.06, 0.00678, 0.00447, -0.00215, 0.000478, -6.26e-05, 4.98e-06, -2.37e-07, 6.2e-09, -6.86e-11),
    6: (-6.76, 0.00672, 0.00938, -0.00376, -0.000699, 0.00137, -0.000696, 0.000184, -2.5e-05, 1.37e-06),
    7: (5.63, 0.00274, 0.0143, -0.00686, -0.0115, 0.0207, -0.0141, 0.00499, -0.000924, 7.15e-05),
    8: (-20.9, 0.00165, 0.0219, -0.0333, 0.0285, -0.0126, 0.00301, -0.000397, 2.74e-05, -7.75e-07),
    9: (13.6, -0.00316, -0.00382, 0.00155, -0.000262, 2.53e-05, -1.49e-06, 5.28e-08, -1.03e-09, 8.57e-12),
    10: (-14.1, -0.0214, -0.00841, 0.00973, -0.0103, 0.0063, -0.00234, 0.000514, -6.02e-05, 2.89e-06),
    11: (-13.5, -1.05e-19, 2.44e-30, -3.58e-41, 3.27e-52, -1.81e-63, 5.54e-75, -7.14e-87, 5.65e-106, -6.49e-118),
    12: (-59.0, -0.0221, 0.00231, -0.000174, 1.02e-05, -4.18e-07, 1.1e-08, -1.76e-10, 1.54e-12, -5.59e-15),
    13: (-58.6, -0.0204, 0.00157, -5.76e-05, 1.24e-06, -1.67e-08, 1.44e-10, -7.73e-13, 2.38e-15, -3.23e-18),
    14: (11.3, 2.74e-16, -2.79e-15, 8.36e-15, -1.26e-14, 1.08e-14, -5.52e-15, 1.65e-15, -2.69e-16, 1.83e-17),
    15: (-59.0, -1.78e-45, 2.94e-67, -1.33e-89, 3.14e-112, -4e-135, 2.59e-158, -6.68e-182, 4.04e-208, -7.77e-232),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.4, 1.722),  # 1
    (0.0, 3.4, 1.722),
    (0.0, 1.0, None),
    (2.8996, 1.6209, 1.536),
    (-5.7866, 0.2411, None),  # 5
    (-7.184, 0.6253, 1.667),
    (-40.6264, 0.1424, None),
    (-5.5773, 0.585, 1.546),
    (5.9191, 0.345, None),
    (28.2367, 0.23, 1.667),  # 10
    (7.6465, 1.3962, None),
    (7.1327, 0.23, 1.536),
    (6.9455, 0.0357, None),
    (11.4972, 0.3985, 1.667),
    (-1192.9897, 1.0, None),  # 15
    (0.0, 0.21, 1.518),
    (0.0, 4.6436, None),  # 17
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
