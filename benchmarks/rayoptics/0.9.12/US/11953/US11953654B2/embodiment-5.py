"""Miniature camera lens, 4 elements, 2.57 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.83779, 0.064438, -0.32503, 1.5519, -4.8776, 0.0, 0.0, 0.0),
    3: (-90.0, -0.0072116, -1.0667, 1.4672, -4.0314, 0.0, 0.0, 0.0),
    5: (5.0821, -0.40461, 1.1439, -9.4649, 42.99, -47.987, 0.0, 0.0),
    6: (-3.2601, -0.23103, -0.32333, 3.7328, -13.783, 39.818, -36.232, 0.0),
    7: (1.9266, 0.43412, -0.16621, -1.0939, 1.7202, -0.99177, 0.20674, 0.0),
    8: (-5.0378, 0.11497, 1.0032, -2.7614, 3.1125, -1.8077, 0.53316, -0.063497),
    9: (-40.503, 0.0082918, -0.36237, 0.43661, -0.23241, 0.065659, -0.009649, 0.0005826),
    10: (-5.873, -0.14808, 0.049505, -0.012317, 0.0012915, 0.00080173, -0.00033966, 3.6891e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.125, None),  # 1
    (1.08, 0.355, 1.544),
    (4.301, 0.121, None),
    (0.0, 0.185, None),
    (-1.646, 0.22, 1.66),  # 5
    (-2.287, 0.348, None),
    (-2.877, 0.4, 1.544),
    (-0.747, 0.192, None),
    (6.804, 0.3, 1.544),
    (0.72, 0.5, None),  # 10
    (0.0, 0.21, 1.517),
    (0.0, 0.295, None),  # 12
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
