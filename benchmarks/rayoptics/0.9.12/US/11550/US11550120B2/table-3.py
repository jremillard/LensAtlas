"""Miniature camera lens, 4 elements, 0.9994 mm, f/2.0414. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.800681, 0.2677063, -131.75, 8239.498, -249173.9, 3810196.0, -28557330.0, 83037200.0, 0.0, 0.0),
    3: (-699.2924, -5.396646, 181.2408, -7428.431, 256114.0, -6429725.0, 90963020.0, -516720100.0, 0.0, 0.0),
    5: (-14.03136, -18.66688, 155.5455, 6331.536, -344362.0, 7038025.0, -58291450.0, 7899108.0, 2342135000.0, -7817283000.0),
    6: (-4.65657, -20.70022, 462.1414, -7915.026, 86115.98, -568353.6, 2295657.0, -5219291.0, 3996043.0, 10084070.0),
    7: (-226.0879, -2.031115, 4.529216, -156.2223, 816.0027, 396.491, 6281.934, -6812.604, -1776870.0, 7235509.0),
    8: (-9.700554, -4.405551, 33.66285, -241.442, 1042.74, -2332.303, 1883.332, -1935.801, 10724.31, -11232.93),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.727726867, 0.219, 1.535),
    (-4.260379542, -0.01, None),
    (0.0, 0.174, None),
    (-0.424865845, 0.281, 1.535),  # 5
    (-0.215521363, 0.018, None),
    (2.013813486, 0.145, 1.671),
    (0.354866619, 0.091, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.382, None),  # 10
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
