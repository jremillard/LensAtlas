"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.8164, -0.20149, 0.16121, -0.70842, 0.47295),
    3: (-3.2085, -0.19378, -0.012206, 0.081481, -0.10139),
    4: (0.0, 0.053097, 0.029052, -0.018627, 0.0017525),
    5: (-5.2416, 0.039126, 0.032573, 0.0029813, -0.007929),
    6: (0.0, -0.084473, 0.032379, -0.010481, 0.00029594),
    7: (0.0, 0.013909, -0.0096102, 0.0018961, -0.0009808),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-3.5483, 0.9441, 1.52542),
    (-0.7869, 0.1, None),
    (5.1411, 0.6, 1.58423),
    (0.8668, 0.5579, None),  # 5
    (2.7069, 0.731, 1.52542),
    (40.9062, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.5575, None),  # 9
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
