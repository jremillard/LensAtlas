"""Wide-angle lens, 5 elements, 0.932 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-26.361, 0.039879, -0.015349, 0.0036604, -0.00059678, 6.3199e-05, -3.7941e-06, 9.0933e-08),
    5: (0.6871, 0.17532, -0.13827, 0.13839, -0.11542, 0.058198, -0.015011, 0.0014686),
    8: (-6.2438, -0.011484, 0.19383, -1.3403, 4.9301, -9.874, 10.084, -4.0882),
    9: (-0.61996, -0.18632, 0.069675, -0.66477, 1.5033, -1.8591, 1.1943, -0.33261),
    10: (-0.61996, -0.18632, 0.069675, -0.66477, 1.5033, -1.8591, 1.1943, -0.33261),
    11: (-1.6836, 0.049032, -0.19371, 0.49821, -0.70544, 0.57102, -0.24482, 0.043333),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -7.975, None),  # 1
    (10.97, 1.0, 1.804),
    (2.927, 2.177, None),
    (-2.884, 0.894, 1.5444),
    (2.424, 1.019, None),  # 5
    (6.359, 2.758, 1.9229),
    (-4.784, 0.07, None),
    (3.052, 0.842, 1.6613),
    (0.746, 0.0, None),
    (0.746, 1.659, 1.5444),  # 10
    (-1.823, 0.5, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.601, None),  # 15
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
