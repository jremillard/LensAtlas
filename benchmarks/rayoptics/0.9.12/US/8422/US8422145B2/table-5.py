"""Miniature camera lens, 5 elements, 5.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.26, -0.006011, 0.004555, -0.0114, 0.005896, -0.00766, 0.005633, -0.003706),
    2: (0.0, 0.03346, -0.02148, -0.01342, -0.01061, 0.003525, 0.0, 0.0),
    3: (1.248, 0.1407, -0.1057, 0.04976, -0.0179, -0.01431, 0.01182, 0.0),
    4: (0.0, 0.1, -0.04704, 0.01326, 0.01542, -0.01468, 0.005766, 0.0),
    5: (-20.645, -0.05387, -0.00634, -0.001971, 0.002628, 0.0, 0.0, 0.0),
    6: (1.356, -0.04023, 0.0002476, 0.001005, 0.000617, 0.0, 0.0, 0.0),
    7: (-0.508, 0.05679, -0.04556, 0.02594, -0.007443, 0.0008944, 0.0, 0.0),
    8: (-0.656, 0.03073, -0.005791, -0.000859, 0.001367, -0.0001517, 0.0, 0.0),
    9: (-29.637, -0.06996, 0.0153, -0.001966, 5.619e-05, 2.207e-05, -1.613e-06, -4.417e-08),
    10: (-5.617, -0.04594, 0.01064, -0.002039, 0.0002506, -2.003e-05, 9.526e-07, -2.202e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.974, 0.72, 1.5311),  # 1
    (-14.375, 0.15, None),
    (-4.1, 0.35, 1.6142),
    (55.8, 0.36, None),
    (5.6, 0.34, 1.5311),  # 5
    (3.868, 0.75, None),
    (-3.01, 0.82, 1.5311),
    (-1.634, 0.27, None),
    (4.156, 0.88, 1.5311),
    (1.582, 0.83, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.77, None),  # 12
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
