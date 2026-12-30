"""Miniature camera lens, 3 elements, 1.4 mm, f/2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1591, 0.63484, 143.58, -14315.0, 826590.0, -29314000.0, 645400000.0, -8605100000.0, 63561000000.0, -199610000000.0),
    2: (21.5444, -0.98971, -31.025, -2022.6, 397200.0, -30715000.0, 1220600000.0, -26473000000.0, 295910000000.0, -1322000000000.0),
    4: (-0.249, 8.0139, 178.0, -30242.0, 2309500.0, -99769000.0, 2485100000.0, -32584000000.0, 159850000000.0, 269740000000.0),
    5: (-8.1319, 0.8527, -186.25, 8491.3, -256660.0, 5325600.0, -71395000.0, 585160000.0, -2625900000.0, 4875800000.0),
    6: (19.9073, 6.7281, -336.02, 9262.4, -195220.0, 2951600.0, -30170000.0, 195370000.0, -714240000.0, 1114100000.0),
    7: (3.7438, -0.89244, -5.9931, 118.31, -1861.4, 19382.0, -128950.0, 524400.0, -1185000.0, 1142100.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4532, 0.3131, 1.54),  # 1
    (-2.7837, 0.03, None),
    (0.0, 0.1406, None),
    (-0.2526, 0.23, 1.67),
    (-0.4499, 0.03, None),  # 5
    (-2.7451, 0.3027, 1.62),
    (-2.4918, 3.124722, None),  # 7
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
