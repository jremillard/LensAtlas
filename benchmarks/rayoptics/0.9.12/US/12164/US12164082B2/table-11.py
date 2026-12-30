"""Wide-angle lens, 7 elements, 1.88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (29.8481, 0.36289, -0.38169, 0.33038, -0.17483, 0.039433, 0.0, 0.0),
    2: (-39.6173, 1.1027, -1.7347, 4.5318, -6.9807, 6.985, 0.0, 0.0),
    4: (-40.9489, 0.2032, -0.28868, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-43.5341, -0.57271, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (6.358, -0.52562, -0.31659, 0.25211, -2.8736, 5.969, -4.3596, 0.0),
    7: (-7.4684, -0.17453, 0.24983, -0.96078, 0.9554, -0.3827, 0.0, 0.0),
    8: (1.7935, -0.39026, 0.55129, -0.35839, -0.60411, 1.1961, -0.75086, 0.15657),
    9: (-0.1473, -0.63311, 2.1621, -3.6445, 3.5852, -1.6386, 0.07003, 0.14717),
    10: (2.9201, -0.70764, 2.7894, -4.79, 5.316, -3.7279, 1.4499, -0.23751),
    11: (4.5836, 0.084061, -0.63482, 1.5693, -1.6061, 0.87825, -0.26365, 0.033717),
    12: (-2.3012, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-29.4346, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.8769, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-2.2912, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.0, 0.28, 1.65),  # 1
    (2.1949, 0.356, None),
    (0.0, 0.0096, None),
    (3.4338, 0.5989, 1.55),
    (-9.6064, 0.042, None),  # 5
    (2.2789, 0.25, 1.67),
    (1.8212, 0.05, None),
    (1.8971, 0.9029, 1.55),
    (-1.2774, 0.04, None),
    (-2.3269, 0.25, 1.67),  # 10
    (-3.9972, 0.0854, None),
    (11.1957, 0.28, 1.65),
    (9.3624, 0.0524, None),
    (0.6715, 0.3018, 1.54),
    (0.4947, 0.5276, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3, None),  # 17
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
