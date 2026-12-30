"""Miniature camera lens, 6 elements, 3.67 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.73824, -0.029869, -0.0051558, -0.10234, 0.093468, -0.038137, -0.15258, 0.0),
    3: (-1.0, -0.018948, -0.00134, -0.041954, -0.21518, 0.13033, -0.026303, 0.0),
    4: (-1.0, -0.11516, 0.15103, -0.037101, -0.349, 0.22739, 0.068536, 0.0),
    5: (-5.6154, -0.038675, 0.083619, 0.049392, -0.26627, 0.19755, -0.044335, 0.0),
    6: (-1.0, -0.075992, -0.15095, 0.31091, -0.63246, 0.49802, -0.10436, -0.033612),
    7: (1.0, 0.033774, -0.11879, 0.20304, -0.31808, 0.22008, -0.055818, 0.0069569),
    8: (-4.7279, -0.048791, 0.11697, -0.039901, 0.0054138, -0.00084307, 0.00027953, 0.0),
    9: (-1.3153, -0.03802, 0.10799, -0.15032, 0.13238, -0.057622, 0.012026, -0.00091173),
    10: (-20.0, -0.010999, -0.015761, 0.0078413, -0.0019677, 0.00043471, -0.0001259, 0.0),
    11: (1.8346, -0.0049626, -0.017298, 0.010048, -0.0028627, 0.0005779, -7.8221e-05, 3.8207e-06),
    12: (-6.1839, -0.051118, -0.015288, 0.011871, -0.002528, 0.00024092, -9.0655e-06, 1.6611e-08),
    13: (-3.7977, -0.049537, 0.0077175, -0.00062528, -9.4533e-05, 2.8745e-05, -3.1333e-06, 1.4484e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.13, None),  # 1
    (1.882, 0.492, 1.535),
    (-6.612, 0.052, None),
    (6.962, 0.22, 1.614),
    (2.018, 0.576, None),  # 5
    (31.947, 0.278, 1.535),
    (-3.207, 0.174, None),
    (-1.119, 0.521, 1.535),
    (-1.391, 0.068, None),
    (-9.701, 0.3, 1.535),  # 10
    (-312.5, 0.098, None),
    (1.437, 0.789, 1.535),
    (1.195, 0.6, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.539, None),  # 15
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
