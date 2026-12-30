"""Microscope built into a smartphone, 1x, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-6.98, 0.0239, 8.89e-05, -0.00154, 0.000173, 0.000168, -2.49e-05, -6.09e-07),
    4: (-3.63, 0.0451, -0.0133, 0.000532, 0.000608, 2.02e-05, 1.94e-06, -4.16e-06),
    5: (-2.22, 0.0336, 0.056, -0.101, 0.0656, -0.0468, 0.0214, -0.00348),
    6: (-4.25, 0.234, -0.136, -0.0796, 0.0315, 0.0247, -0.0101, 0.0091),
    11: (0.0861, -0.00369, -0.00114, -0.00292, 0.000664, 0.000353, -0.000712, 0.0),
    12: (-30.0, 0.00447, 0.00594, -0.00209, -0.00874, -0.00498, 0.00691, 0.0),
    13: (-30.0, 0.00827, 0.0419, -0.0266, -0.0069, 0.00956, 7.35e-05, 0.0),
    14: (-2.3, 0.0227, 0.0544, -0.0329, 0.0242, -0.00122, 0.000294, 0.0),
    15: (8.25, -0.0432, -0.00403, 0.0157, -0.00375, -0.00888, 0.00763, 0.0),
    16: (2.99, -0.0226, 0.00304, 0.00219, -0.000268, -0.000146, 0.000106, 0.0),
    17: (0.307, -0.00854, 0.00267, -0.000687, 4.38e-05, 8.97e-05, 2.9e-07, 0.0),
    18: (-3.57, -0.0359, 0.0103, -0.00205, 0.000362, -3.27e-06, -7.47e-07, 0.0),
    19: (-2.03, -0.0354, 0.0094, -0.000407, -0.000145, 2.68e-05, -1.43e-06, 0.0),
    20: (-21.4, -0.0292, 0.00493, -0.000684, 6.24e-05, -4.4e-06, 1.88e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.8, 1.5168),  # 1
    (0.0, 0.9, None),
    (-1.41, 0.62, 1.50914),
    (-1.61, 0.08, None),
    (1.04, 0.73, 1.50914),  # 5
    (0.949, 0.53, None),
    (-51.7, 0.4, 1.84666),
    (2.88, 1.34, 1.743),
    (-2.88, 0.4, None),
    (0.0, 0.4, None),  # 10
    (1.87, 0.99, 1.5447),
    (-12.9, 0.1, None),
    (-77.8, 0.3, 1.632),
    (3.13, 0.52, None),
    (-7.8, 0.49, 1.632),  # 15
    (-5.36, 0.45, None),
    (-3.73, 0.89, 1.5447),
    (-1.73, 0.67, None),
    (-3.74, 0.5, 1.5447),
    (3.35, 0.6, None),  # 20
    (0.0, 0.15, 1.5163),
    (0.0, 0.352, None),  # 22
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
