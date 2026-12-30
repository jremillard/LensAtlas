"""Wide-angle lens, 7 elements, 1.313 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (180.1446, 7.0676e-05, -0.00023805, 1.9866e-05, -6.9437e-07, 8.868e-09),
    4: (-0.8771, 0.014601, 0.00069578, 0.00017123, -0.00021342, 2.6532e-05),
    7: (0.0, -0.0008726, 0.00022247, -0.00032305, -0.00087352, 0.00041854),
    8: (0.0, 0.0012141, -0.0010519, -0.0035935, -0.0017815, 0.0021556),
    10: (3.7997, 0.0064386, 0.0016123, 0.0042961, -0.01954, 0.014457),
    11: (-0.8956, -0.075662, -0.0043816, -0.0357, 0.017567, -0.0040711),
    12: (-1.2717, -0.0085874, 0.0001957, 0.0005615, 5.7667e-05, -3.0692e-05),
    13: (-11.6688, 0.0013673, 0.0020909, 0.00010321, -1.0782e-05, -1.119e-06),
    14: (0.4716, 0.0093275, 0.0012388, 0.00062593, -0.00012209, 2.484e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.7, 0.95, 1.8),  # 1
    (3.8, 2.4, None),
    (79.6, 0.88, 1.53),
    (1.5, 1.87, None),
    (14.3, 1.89, 1.92),  # 5
    (-7.4, 0.3, None),
    (-138.0, 0.87, 1.53),
    (179.0, 0.05, None),
    (0.0, 0.1, None),
    (4.9, 2.2, 1.53),  # 10
    (-1.4, 0.55, 1.64),
    (-14.5, 0.23, None),
    (4.45, 1.8, 1.54),
    (-4.0, 1.05, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.85, None),  # 18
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
