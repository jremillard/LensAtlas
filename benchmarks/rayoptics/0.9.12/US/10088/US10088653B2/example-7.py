"""Miniature camera lens, 5 elements, 3.04 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2638, 0.15152, 0.079865, -0.003281, -0.42139, -0.97246, 13.018, -20.351),
    2: (-4.4883, 0.04927, -0.3467, 2.5343, -11.709, 19.914, -0.9124, -34.259),
    3: (-14.5156, -0.072034, -1.31, 8.6111, -33.999, 46.487, 27.88, -102.01),
    4: (-21.0165, -0.36831, 0.24541, -1.1274, 2.3862, -2.9009, -6.4539, 15.447),
    5: (-1.2194, -0.36494, 0.97843, -2.8874, 3.5786, -4.6788, 7.3372, -2.288),
    6: (-3.7836, -0.32166, 0.62958, -0.96993, 1.1019, -1.297, 1.6202, -0.72142),
    7: (283.8064, -0.15494, -0.33738, 1.2266, -3.2601, 5.0588, -4.1832, 1.3911),
    8: (-3.0058, -0.048505, -0.18908, 0.14891, -0.049689, 0.0042559, 0.0063776, -0.0032073),
    9: (-213.8123, -0.81646, 0.68353, -0.30577, 0.084554, -0.014547, 0.0014518, -6.6509e-05),
    10: (-6.5154, -0.36266, 0.32895, -0.1841, 0.064921, -0.01419, 0.0017459, -9.1822e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1436, 0.3745, 1.5),  # 1
    (3.3691, 0.21, None),
    (-6.6392, 0.4107, 1.54),
    (-2.1591, 0.1452, None),
    (-1.26, 0.2396, 1.64),  # 5
    (-2.206, 0.2291, None),
    (-17.4637, 0.8137, 1.54),
    (-1.2383, 0.299, None),
    (2.8243, 0.2151, 1.54),
    (0.7236, 0.202, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.5097, None),  # 12
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
