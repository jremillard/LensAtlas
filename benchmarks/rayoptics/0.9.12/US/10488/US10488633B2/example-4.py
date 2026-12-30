"""Miniature camera lens, 5 elements, 6.63 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.003044112, -0.0006657011, -0.0006384812, 0.000137967, -5.876162e-05, 0.0),
    3: (0.0, -0.008452881, -0.004126613, 0.001760778, -0.0005237809, 4.403434e-05, 0.0),
    4: (0.0, 0.001612968, -0.001418453, 0.001322713, -0.0001535445, 0.0, 0.0),
    5: (0.0, 0.007136121, 0.00222526, -0.0004906232, 0.0003506202, -3.126885e-05, 0.0),
    6: (0.0, -0.01041022, 0.001341252, 4.703229e-05, -0.0002925072, 0.0001040511, 0.0),
    7: (36588.098197, -0.02206946, 0.004964707, -0.0008798997, 6.364621e-05, 5.903525e-06, 0.0),
    8: (0.0, -0.02872039, 0.00352577, -0.000378369, 6.570503e-06, 7.701422e-07, 0.0),
    9: (-0.704637, -0.02186476, 0.002967636, -0.0002938684, 1.738456e-05, -4.996629e-07, 4.449369e-09),
    10: (0.0, -0.02206083, 0.0009031426, 3.013751e-05, -1.974726e-06, 9.62357e-09, 6.835921e-11),
    11: (0.0, -0.01448008, 0.0006947833, -2.448315e-05, -5.647896e-08, 5.275035e-09, 8.315521e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.16128, 1.2591, 1.535),
    (-17.4649, 0.1, None),
    (-23.08917, 0.6, 1.6397),
    (8.0386, 0.39971, None),  # 5
    (33.47049, 1.0, 1.535),
    (415.97983, 0.59028, None),
    (4.03603, 1.0, 1.535),
    (4.34293, 0.99615, None),
    (6.93635, 1.54225, 1.535),  # 10
    (4.87208, 0.957602, None),  # 11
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
