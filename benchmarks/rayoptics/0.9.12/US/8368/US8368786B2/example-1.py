"""Miniature camera lens, 6 elements, 3.704 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it
DISTANCE = 1456.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.305958, -0.0130816, -0.00381369, -0.00705497, -0.0152999, 0.0),
    4: (20.2241, 0.0210611, -0.171489, 0.518291, -0.83128, 0.0),
    5: (5.15349, -0.00146432, 0.0741202, 0.320063, -0.356834, 0.0411694),
    8: (2.05378, -0.0435175, 0.0880698, 0.0560302, 0.00174354, -0.0120205),
    9: (0.0324213, -0.292113, 0.12251, -0.00335706, -0.00741606, 0.00119605),
    12: (-6.34748, -0.0961452, 0.02679, -0.00667033, 0.000892508, -1.39287e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.252, 0.25, 1.52),  # 1
    (0.0, 0.5, 1.474),
    (0.0, 0.05, 1.52),
    (4.909, 0.442, None),
    (-1.885, 0.05, 1.52),  # 5
    (0.0, 0.5, 1.474),
    (0.0, 0.25, 1.52),
    (-2.175, 0.424, None),
    (3.265, 0.156, 1.52),
    (0.0, 0.5, 1.474),  # 10
    (0.0, 0.088, 1.55),
    (1.551, 0.531, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.054, None),  # 14
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_b1"] = focal_length(build(ROWS[0:4], first=1))
out["f_b2"] = focal_length(build(ROWS[4:8], first=5))
out["f_b3"] = focal_length(build(ROWS[8:12], first=9))
print(json.dumps(out))
