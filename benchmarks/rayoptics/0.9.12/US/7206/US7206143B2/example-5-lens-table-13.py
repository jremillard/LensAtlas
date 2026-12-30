"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (13.4593, -0.011668, -0.028971, 0.017719),
    5: (0.0, 0.035029, -0.037895, -0.020912),
    6: (0.0, 0.15738, -0.04564, -0.016164),
    7: (-1.1579, 0.010562, 0.0097077, 0.001116),
    8: (-5.0422, -0.021966, -0.008169, 0.0011173),
    9: (-3.7633, -0.037055, 0.0012836, -8.2364e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8466, 0.7629, 1.6516),  # 1
    (-18.1171, 0.1, None),
    (0.0, 0.4494, None),
    (-4.3919, 0.6, 1.58423),
    (12.6091, 0.213, None),  # 5
    (-3.6435, 0.8891, 1.52542),
    (-1.8034, 0.2, None),
    (1.9373, 0.8025, 1.52542),
    (1.6919, 1.9536, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.3184, None),  # 11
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
