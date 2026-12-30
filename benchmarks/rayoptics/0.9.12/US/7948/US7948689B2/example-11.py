"""Miniature camera lens, 2 elements, 3.02 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-7.4565, 1.2453, -4.4763, 18.721, -34.537, -64.973, 398.28, -489.77, 0.0, 0.0),
    4: (0.2015, 0.2607, -1.0727, 15.985, -58.688, -46.661, 875.18, -1516.7, 0.0, 0.0),
    5: (3.4614, -0.35777, 1.9523, -32.217, 214.13, -633.07, 0.029145, 2799.0, -6411.0, 4313.0),
    6: (50.0, -0.069118, -0.074214, 0.076844, -0.037593, -0.0095782, 0.010335, 0.0022351, -0.0031299, 0.00049801),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, -0.135, None),
    (0.9322, 0.729, 1.58313),
    (1.7093, 0.54, None),
    (-5.722, 1.13, 1.58313),  # 5
    (0.0, 0.1, None),
    (0.0, 0.21, 1.51633),
    (0.0, 0.192, None),
    (0.0, 0.5, 1.4714),
    (0.0, 0.005, None),  # 10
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
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
