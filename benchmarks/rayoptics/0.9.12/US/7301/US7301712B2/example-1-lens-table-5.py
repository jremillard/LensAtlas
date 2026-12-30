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
    2: (7.7613, -0.2065, 0.23824, -1.1397, 0.83716),
    3: (-2.9922, -0.1918, -0.020698, 0.047778, -0.07077),
    4: (0.0, 0.0085549, -0.0033173, 0.020235, -0.0049724),
    5: (-5.4085, -0.0098822, 0.038108, -0.02311, 0.0062728),
    6: (0.0, -0.060997, 0.035388, -0.0093482, 0.00051984),
    7: (-21.9717, -0.038938, 0.017109, -0.00126, -0.00045069),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-7.5279, 1.075, 1.52542),
    (-0.7163, 0.101, None),
    (-12.1467, 0.6, 1.58423),
    (0.8291, 0.6439, None),  # 5
    (3.4262, 1.2447, 1.52542),
    (-3.5308, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.3259, None),  # 9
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
