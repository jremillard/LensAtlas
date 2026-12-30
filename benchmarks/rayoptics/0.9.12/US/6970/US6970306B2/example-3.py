"""Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/2.74, example 3. RayOptics 0.9.12.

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
    2: (2.551, -0.049813, -0.030579, -0.012902, 0.0015992),
    3: (-0.312, -0.030082, -0.052543, 0.066327, -0.002931),
    4: (-2.421, -0.26712, 0.33888, -0.13097, 0.026653),
    5: (-0.855, 0.026529, 0.068041, -0.011766, 0.0),
    6: (-4.823, -0.0027589, -0.0041527, 0.00019328, 0.0),
    7: (-6.073, -0.0057519, -0.003422, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.272, None),  # 1
    (2.234, 1.355, 1.494),
    (-1.601, 0.334, None),
    (-0.591, 0.7, 1.591),
    (-1.5, 0.1, None),  # 5
    (1.191, 0.998, 1.494),
    (2.217, 0.592, None),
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
