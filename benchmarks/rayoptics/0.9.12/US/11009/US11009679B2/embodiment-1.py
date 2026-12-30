"""Infrared projection lens, 3 elements, 5.97 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-69.507, 0.26183, -0.26153, 0.097126, -0.012788, 0.0015759, 0.0023038),
    3: (-6.5824, 0.093099, -0.19801, 0.10107, 0.056492, -0.081979, 0.029121),
    5: (-0.49731, -0.16216, -0.55685, -1.7392, 6.3501, -6.4523, 2.2633),
    6: (-0.80491, -4.8088, -8.4992, -143.01, 2121.2, -13929.0, 37563.0),
    7: (-0.5539, 0.6354, -501.8, 26285.0, -701070.0, 8730400.0, -41319000.0),
    8: (-1.5357, -3.1526, 47.309, -755.92, 6084.4, -24555.0, 39097.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (4.978, 0.724, 1.6237),
    (-1.619, -0.224, None),
    (0.0, 0.25, None),
    (0.687, 0.72, 1.6237),  # 5
    (0.193, 1.012, None),
    (-0.334, 0.532, 1.6237),
    (-0.445, 0.499, None),  # 8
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
