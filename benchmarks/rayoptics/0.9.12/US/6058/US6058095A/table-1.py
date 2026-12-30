"""Disc objective of two lenses, NA 0.80, 1.83 mm, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.098342, -0.00335213, -0.000612803, -0.000167781, -7.8669e-05, 1.45905e-05, -1.03594e-05),
    2: (-5.574578, 0.00266412, -0.0016085, -0.00152011, -0.00183517, 0.000275197, 0.000258063),
    3: (-0.113115, 0.00564267, -0.00239467, 0.0053698, -0.0139509, -0.00831405, 0.00194854),
    4: (-34.597713, -0.172244, 0.317741, 5.43683, -29.5791, 1.27036e-16, 9.51503e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.41728, 1.920128, 1.727),  # 1
    (6.10659, 0.381566, None),
    (1.135, 1.268447, 1.727),
    (2.22598, 0.2, None),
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
