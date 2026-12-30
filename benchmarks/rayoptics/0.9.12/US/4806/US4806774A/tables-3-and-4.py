"""Fourier inspection lens for patterned wafers, folded, with aspheric plate, 10x, 442.5 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it
DISTANCE = 28.5039  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -7.37706e-07, -5.25329e-10, 5.10552e-13, -1.14906e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30.8674, 4.826, 1.613605),  # 1
    (-38.4006, 2.1198, None),
    (-28.1656, 9.525, 1.715683),
    (-38.8061, 0.5, None),
    (-72.2881, 11.9413, 1.844005),  # 5
    (-55.4938, 0.5, None),
    (-635.9805, 6.985, 1.844005),
    (-103.2759, 0.5, None),
    (88.8919, 7.2182, 1.844005),
    (210.994, 2.8849, None),  # 10
    (0.0, 3.0, 1.466149),
    (0.0, 67.5, None),
    (0.0, 3.0, 1.466149),
    (0.0, 0.0, None),
    (0.0, 5.0, 1.466149),  # 15
    (0.0, 5.0, 1.466149),
    (0.0, 0.0, None),
    (0.0, 3.0, 1.466149),
    (0.0, 34.0, None),
    (0.0, 5.0, 1.526025),  # 20
    (0.0, 34.3, None),
    (0.0, 5.0, 1.746868),
    (0.0, 1.5, None),
    (44.764, 5.08, 1.844005),
    (50.2426, 9.2819, None),  # 25
    (-47.1953, 3.81, 1.466149),
    (-80.9227, 123.9232, None),
    (-72.3297, 6.35, 1.844005),
    (-61.963, 311.8775, None),
    (43.6306, 5.08, 1.466149),  # 30
    (49.534, 13.3624, None),
    (-36.1991, 5.08, 1.844005),
    (-42.2545, 275.6579, None),  # 33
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f1"] = focal_length(build(ROWS[0:10], first=1))
out["f2"] = focal_length(build(ROWS[23:33], first=24))
out["bf"] = focus(lens)
print(json.dumps(out))
