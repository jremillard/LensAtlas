"""Miniature camera lens, 6 elements, 3.83 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.1991, 0.161593, -0.258555, 0.194008, -0.1561, 0.0461783, -0.0618926),
    3: (-1.0, -0.10377, -0.0578211, -0.15082, 0.346337, -0.565162, 0.336529),
    4: (-21.3745, -0.0701595, -0.148779, 0.354536, -1.06716, 1.42087, -0.682936),
    5: (-1.0, -0.0973188, -0.0726591, 0.216016, -0.485999, 0.454785, -0.113046),
    6: (-1.0, -0.153933, -0.0604436, 0.312052, -0.554006, 0.357863, 0.0),
    7: (-29.0546, -0.103791, -0.0311108, 0.0701845, -0.112582, 0.0593569, 0.0),
    8: (39.9656, -0.128534, 0.0236548, -0.205122, 0.282044, -0.17653, 0.0546829),
    9: (129.067, -0.135956, 0.0223357, 0.00123163, 0.00258147, 0.0, 0.0),
    10: (3.96666, 0.0348095, 0.00482142, 0.00364655, -0.0024585, 0.0, 0.0),
    11: (-6.76586, -0.154873, 0.155252, -0.133285, 0.0699563, -0.014726, 0.000577306),
    12: (-1.0, -0.127976, -0.00635168, 0.00800466, 2.30316e-06, 0.000191112, -0.000175106),
    13: (-2.45285, -0.0932737, 0.0310108, -0.00836876, 0.00146858, -0.000148833, 6.27162e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.08, None),  # 1
    (2.09055, 0.343, 1.535),
    (3.9518, 0.154, None),
    (4.7245, 0.475, 1.53),
    (-2.94071, 0.07, None),  # 5
    (-5.2529, 0.25, 1.614),
    (6.6632, 0.521, None),
    (-7.1284, 0.28, 1.614),
    (-15.7786, 0.1, None),
    (-3.3265, 0.585, 1.53),  # 10
    (-1.62287, 0.144, None),
    (3.0169, 1.013, 1.53),
    (1.4113, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.324, None),  # 15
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
