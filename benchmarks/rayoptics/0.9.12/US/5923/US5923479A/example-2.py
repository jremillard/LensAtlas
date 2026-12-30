"""Wide-angle lens, 9 elements, 20.09999 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.0, -2.6702e-10, 8.7039e-13, 3.0516e-15, -1.266e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (123.1835, 3.6624, 1.48749),  # 1
    (-453.8146, 3.5, None),
    (75.115, 1.6712, 1.62041),
    (24.435, 5.015, None),
    (-3055.3564, 1.5, 1.72),  # 5
    (29.1066, 22.4457, None),
    (-516.9597, 5.0, 1.76182),
    (-59.9109, 30.3432, None),
    (0.0, 2.0, None),
    (37.2341, 1.7, 1.7),  # 10
    (24.7815, 2.5, None),
    (-116.7301, 5.0, 1.78472),
    (-98.1781, 8.4026, None),
    (40.4685, 5.0, 1.48749),
    (-50.8073, 16.1075, None),  # 15
    (50.0784, 1.6, 1.76182),
    (25.7795, 2.9061, None),
    (35.6972, 4.9318, 1.48749),
    (-61.0752, 2.2144, None),
    (1421000.0, 0.0, 1001.0),  # 20
    (0.0, 2.0, 1.694),
    (0.0, 1.5, None),
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, None),
    (0.0, 50.0, 1.58267),  # 25
    (0.0, 1.4999, None),  # 26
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
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:26], first=10))
print(json.dumps(out))
