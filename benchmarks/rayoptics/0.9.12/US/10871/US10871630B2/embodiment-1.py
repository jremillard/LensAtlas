"""Miniature camera lens, 6 elements, 4.359 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.017693, -0.015755153, -0.005619936, -0.017366613, 0.013579681, -0.008916195, 0.005161853, -0.00181),
    2: (8.2647, -0.018521324, -0.049796228, 0.032663229, 0.003691312, -0.012750419, 0.004594313, -0.001410178),
    3: (4.0097, 0.022433871, -0.029935749, 0.011907488, 0.041732918, -0.027786513, -0.001459045, 0.001729615),
    4: (-367.39, -0.028602589, 0.014407165, -0.13679632, 0.07018318, 0.015716381, -0.013011494, 0.000878518),
    5: (-0.90569, -0.129209, -0.002749979, -0.039671581, -0.034356267, 0.086577158, -0.031362133, 0.001923009),
    6: (-10.304, -0.017322692, 0.042563758, -0.12734331, 0.19656843, -0.12992349, 0.032383609, 0.000776349),
    7: (-102.81, 0.005163059, -0.014196842, 0.069794768, -0.056917656, -0.003546936, 0.0243, -0.00916),
    8: (-340.48, -0.005028303, -0.07834237, 0.12495106, -0.097215508, 0.042306349, -0.00665, -0.000228),
    9: (-32.712, 0.13700483, -0.2898899, 0.3943106, -0.43845423, 0.305, -0.116, 0.0177),
    10: (-18.369, -0.091973102, 0.21114286, -0.26301251, 0.174, -0.0653, 0.0127, -0.000986),
    11: (-16.108, -0.091973102, 0.031350515, -0.003239156, 2.08336e-05, 4.23233e-05, 2.18e-06, -9.43e-07),
    12: (-5.062, -0.13601557, 0.015638722, -0.002691807, 0.000183, 3e-06, -6.16e-07, -8.18e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.012, 0.345, 1.6073),  # 1
    (4.218, 0.061, None),
    (4.302, 0.649, 1.5422),
    (13.679, 0.042, None),
    (4.941, 0.229, 1.6411),  # 5
    (2.5, 0.226, None),
    (7.583, 0.527, 1.5208),
    (-16.255, 0.452, None),
    (-3.725, 0.437, 1.7098),
    (-8.612, 0.08, None),  # 10
    (1.702, 1.119, 1.5299),
    (1.395, 0.466, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.46, None),  # 14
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
