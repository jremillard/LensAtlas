"""Phone camera lens of three aspheric lenses with the stop in front, 3.3 mm, f/2.79, example 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.977, 0.0027064, -0.016052, 0.0, 0.0),
    3: (-4.088, 0.038682, -0.20943, 0.14204, -0.020289),
    4: (-2.936, -0.059906, -0.0020033, 0.030355, 0.0012816),
    5: (-8.182, -0.044737, 0.03359, -0.0031192, 0.0),
    6: (-5.441, -0.049849, -0.0030238, -0.0020829, 0.0),
    7: (-2.687, -0.038208, -0.00078511, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.515, None),  # 1
    (3.214, 1.737, 1.81),
    (-1.104, 0.137, None),
    (-0.621, 0.883, 1.935),
    (-2.247, 0.303, None),  # 5
    (1.429, 1.098, 1.533),
    (2.515, 0.476, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.5, None),  # 9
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
out["f1"] = focal_length(build(ROWS[1:3], first=2))
out["f2"] = focal_length(build(ROWS[3:5], first=4))
out["f3"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))
