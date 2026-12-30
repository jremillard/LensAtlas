"""Miniature camera lens, 6 elements, 4.667 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.026, -0.007, -0.042, 0.036, -0.026, 0.001),
    3: (22.379, -0.033, -0.018, -0.03, 0.024, -0.009, 0.0),
    4: (48.41, -0.017, -0.003, -0.026, 0.026, -0.003, 0.0),
    5: (-1.297, -0.021, 0.008, -0.016, 0.019, -0.006, 0.0),
    6: (0.0, 0.028, -0.018, 0.012, 0.007, -0.003, 0.0),
    7: (0.0, 0.033, -0.021, 0.011, -0.002, 0.001, 0.0),
    8: (-4.087, -0.084, 0.06, -0.02, 0.009, -0.002, 0.0),
    9: (-0.583, -0.024, 0.043, -0.015, 0.007, -0.001, 0.0),
    10: (-2.016, -0.003, -0.001, 0.0, 0.0, 0.0, 0.0),
    11: (-6.136, -0.003, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.134, -0.073, 0.026, -0.006, 0.001, 0.0, 0.0),
    13: (-3.967, -0.051, 0.014, -0.003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.03, None),  # 1
    (2.9415, 0.645, 1.547),
    (-7.105, 0.139, None),
    (-9.9183, 0.414, 1.547),
    (-2.6021, 0.1, None),  # 5
    (-2.5771, 0.451, 1.62),
    (-39.5869, 0.636, None),
    (-1.7029, 0.767, 1.547),
    (-1.7787, 0.1, None),
    (4.4438, 0.552, 1.547),  # 10
    (3.5862, 0.224, None),
    (1.903, 0.789, 1.547),
    (1.4782, 0.387, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.752, None),  # 15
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
