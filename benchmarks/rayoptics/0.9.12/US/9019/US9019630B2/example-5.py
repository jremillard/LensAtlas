"""Miniature camera lens, 3 elements, 2.82 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.6368, 0.037375, -0.19509, -1.5605, 3.6067, -4.7412, 0.0),
    2: (0.19636, -0.31481, -0.44794, 2.2946, -6.8502, 7.7828, 0.0),
    4: (-1.4805, -0.14855, 0.99527, 8.7122, -29.305, 26.425, 0.0),
    5: (-2.5717, -0.15227, 1.1881, 2.1143, -4.9754, 2.0035, 0.0),
    6: (-0.60079, -0.33094, 0.15975, -0.046899, 0.0060024, -0.017764, 0.0092404),
    7: (-5.7951, -0.15807, 0.061468, -0.030917, 0.013806, -0.0056149, 0.0010127),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.653, 0.528, 1.544),  # 1
    (-3.117, -0.068, None),
    (0.0, 0.489, None),
    (-0.687, 0.24, 1.634),
    (-0.941, 0.616, None),  # 5
    (1.914, 0.584, 1.65),
    (1.472, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.412, None),  # 9
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
