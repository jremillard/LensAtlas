"""Disc objective of two lenses, NA 0.80, 1.83 mm, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.133331, -0.00396302, -0.00136579, -0.000269158, -1.40877e-05, 1.30101e-06, -1.48648e-05),
    2: (-3.211588, 0.00307942, -0.00169672, -0.00152057, -0.000710548, -0.000165963, 0.000261243),
    3: (-0.090747, -0.00093393, -0.00405559, -0.00606131, -0.00497401, -0.00318784, -0.00784888),
    4: (-1932.30073, 0.180398, -0.249506, -0.392373, 2.45165, 2.03472e-13, 1.24909e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.15182, 2.085603, 1.494122),  # 1
    (8.28264, 0.311261, None),
    (1.08326, 1.436933, 1.587007),
    (-4.03999, 0.2, None),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.0, None),  # 6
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
