"""Miniature camera lens, 7 elements, 6.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0263, -0.0012372, 0.0073054, -0.013673, 0.016459, -0.012807, 0.0064084, -0.0019944, 0.00035053, -2.6732e-05),
    2: (10.3469, -0.0030576, -0.00016668, 0.023119, -0.049249, 0.0521, -0.032199, 0.011754, -0.0023498, 0.00019811),
    3: (9.7151, -0.012928, 0.00094709, 0.030118, -0.066133, 0.073832, -0.048466, 0.018875, -0.0040346, 0.00036429),
    4: (2.3987, -0.0084167, -0.0017363, 0.033134, -0.087209, 0.1323, -0.12132, 0.066837, -0.020312, 0.0026311),
    5: (90.9503, -0.015335, 0.0057235, -0.031593, 0.071237, -0.092544, 0.071662, -0.032295, 0.0077706, -0.00076699),
    6: (-99.0, -0.011271, -0.011075, 0.038446, -0.083728, 0.11228, -0.091443, 0.044544, -0.011809, 0.0013013),
    7: (-38.9435, -0.018906, -0.023317, 0.059638, -0.10934, 0.12169, -0.083008, 0.033995, -0.0075574, 0.00069403),
    8: (79.3889, -0.023027, -0.0014783, 0.0047335, -0.010278, 0.00854, -0.003763, 0.00090962, -0.00010174, 2.9338e-06),
    9: (59.6526, -0.051036, 0.019679, -0.010463, 0.0035983, -0.0010105, 0.00019385, -1.3079e-05, -1.0824e-06, 1.3434e-07),
    10: (-1.7482, -0.060065, 0.022206, -0.007825, 0.0019909, -0.00039141, 6.6262e-05, -8.27e-06, 5.9736e-07, -1.8039e-08),
    11: (0.3838, -0.026145, -0.00058706, 0.0017109, -0.00080431, 0.00019874, -2.9562e-05, 2.677e-06, -1.344e-07, 2.837e-09),
    12: (-9.1234, -0.00091447, -0.0059431, 0.0017182, -0.00026968, 2.6043e-05, -1.2043e-06, -1.3067e-08, 3.5055e-09, -9.5188e-11),
    13: (-1.1463, -0.023444, 0.0025711, 0.00062884, -0.00015368, 1.4965e-05, -8.1821e-07, 2.6359e-08, -4.6946e-10, 3.578e-12),
    14: (-28.1695, -0.022134, 0.0036695, -0.00030028, 5.4853e-06, 1.0764e-06, -1.0642e-07, 4.555e-09, -9.6379e-11, 8.1094e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3174, 0.9364, 1.546),  # 1
    (10.9122, 0.035, None),
    (5.9148, 0.31, 1.678),
    (3.2, 0.3626, None),
    (13.8233, 0.31, 1.678),  # 5
    (18.8484, 0.1978, None),
    (91.6703, 0.4959, 1.546),
    (-29.8027, 0.5164, None),
    (19.1537, 0.5123, 1.645),
    (7.7338, 0.5163, None),  # 10
    (5.3789, 1.0456, 1.546),
    (-9.6233, 0.8366, None),
    (-3.0672, 0.7016, 1.536),
    (8.9859, 0.1797, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.4463, None),  # 16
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
