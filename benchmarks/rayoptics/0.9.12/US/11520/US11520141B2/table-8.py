"""Miniature camera lens, 7 elements, 2.8 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.88, -0.00392, -0.000285, -0.000404, 4.53e-06, 6.16e-06, -3.61e-07),
    4: (-1.04, -0.00285, -0.0035, -0.000628, 0.000212, -1.26e-05, 1.06e-07),
    5: (-3.84, -0.00433, 0.00291, 0.000361, -0.000138, 1.48e-05, -6.74e-07),
    6: (-2.2, 0.00746, 0.00135, 0.000194, 2.23e-05, -1.28e-05, 7.19e-07),
    7: (31.37, 0.00487, -7.9e-05, 4.36e-05, -3.8e-06, -3.55e-07, 2.58e-08),
    8: (5.0, 0.00112, 0.00017, 4.08e-05, -9.86e-09, 3.17e-07, -2.25e-08),
    9: (3.27, 0.0052, -0.000489, 8.35e-06, 5.94e-06, -4.95e-07, 2.83e-08),
    10: (-40.42, -0.00352, -0.000345, -3.46e-06, -5.12e-06, 4.35e-09, 1.34e-07),
    11: (-5.0, -0.0069, 0.00022, 1.05e-05, -1.26e-05, -1.24e-06, 2.47e-07),
    12: (-10.41, 0.00535, -0.00234, 0.000904, -9.49e-05, -7.97e-07, 2.11e-07),
    13: (-6.85, -0.00896, 0.00139, -9.78e-06, -1.96e-05, 1.9e-06, -1.22e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.03, 0.68, 1.59),  # 1
    (2.99, 0.57, None),
    (1.95, 1.02, 1.54),
    (1.61, 2.65, None),
    (-3.34, 1.02, 1.64),  # 5
    (-3.32, 0.42, None),
    (17.73, 2.12, 1.81),
    (-9.61, 0.42, None),
    (8.45, 2.12, 1.54),
    (-6.88, 0.17, None),  # 10
    (-11.09, 0.85, 1.66),
    (2.54, 2.55, 1.54),
    (-3.57, 3.001379, None),  # 13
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
