"""Reproduction lens for a close object, 12 elements, 69.72 mm, magnification 0.16, NA 0.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 30.2678  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -2.00996e-05, 0.0, 0.0),
    8: (0.0, 1.73466e-05, 0.0, 0.0),
    12: (0.0, 9.05171e-12, 2.95906e-08, 0.0),
    13: (-2.626, -1.95247e-05, 7.51228e-07, 0.0),
    17: (0.0, -4.30248e-05, -5.77162e-08, 0.0),
    18: (0.0, -0.00010466, 1.38884e-07, 0.0),
    21: (0.0, -0.000197625, 0.0, 0.0),
    22: (0.0, -0.000156973, 6.09484e-07, 0.0),
    23: (0.0, -0.000257765, -8.40124e-07, 0.0),
    24: (0.0, -0.000135545, -1.83247e-06, 1.06712e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (201.293, 18.93, 1.91082),  # 1
    (-279.22, 0.5, None),
    (60.002, 20.0, 1.91082),
    (70.444, 35.53, None),
    (78.452, 4.5, 1.70154),  # 5
    (10.629, 10.47, None),
    (46.386, 3.0, 1.53366),
    (-68.282, 0.1, None),
    (11.418, 1.5, 1.72047),
    (8.425, 3.57, None),  # 10
    (0.0, 1.08, None),
    (-29.889, 3.13, 1.53366),
    (-13.747, 0.4, None),
    (-16.912, 1.0, 1.72047),
    (95.296, 5.15, 1.618),  # 15
    (-11.34, 0.1, None),
    (19.476, 5.04, 1.497),
    (-50.35, 4.47, None),
    (67.721, 2.11, 1.59551),
    (19.044, 3.03, None),  # 20
    (-51.602, 2.82, 1.53366),
    (-30.0, 5.2, None),
    (64.48, 5.0, 1.53366),
    (42.674, 3.07, None),
    (0.0, 0.3, 1.51633),  # 25
    (0.0, 0.7, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
print(json.dumps(out))
