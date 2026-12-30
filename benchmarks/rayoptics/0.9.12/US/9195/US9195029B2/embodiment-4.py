"""Miniature camera lens, 6 elements, 4.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.028, -0.008, -0.042, 0.035, -0.027, 0.001),
    3: (23.455, -0.036, -0.02, -0.03, 0.024, -0.008, 0.0),
    4: (48.956, -0.018, -0.006, -0.027, 0.026, -0.002, 0.0),
    5: (-1.334, -0.02, 0.006, -0.017, 0.019, -0.006, 0.0),
    6: (0.0, 0.026, -0.019, 0.013, 0.007, -0.003, -0.001),
    7: (0.0, 0.035, -0.021, 0.011, -0.002, 0.001, 0.0),
    8: (-4.45, -0.084, 0.061, -0.02, 0.009, -0.002, 0.0),
    9: (-0.592, -0.022, 0.044, -0.015, 0.007, -0.001, 0.0),
    10: (-1.344, -0.004, -0.002, 0.0, 0.0, 0.0, 0.0),
    11: (-4.858, -0.001, -0.001, 0.0, 0.0, 0.0, 0.0),
    12: (-4.645, -0.076, 0.026, -0.006, 0.001, 0.0, 0.0),
    13: (-3.752, -0.054, 0.014, -0.003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.03, None),  # 1
    (2.9748, 0.641, 1.547),
    (-6.5505, 0.122, None),
    (-8.9024, 0.407, 1.547),
    (-2.7695, 0.1, None),  # 5
    (-2.7861, 0.406, 1.62),
    (-123.3492, 0.662, None),
    (-1.7683, 0.678, 1.547),
    (-1.6417, 0.1, None),
    (4.085, 0.458, 1.547),  # 10
    (3.2046, 0.26, None),
    (1.7027, 0.682, 1.547),
    (1.3148, 0.403, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.754, None),  # 15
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
# From surface 13, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[12:-1])
print(json.dumps(out))
