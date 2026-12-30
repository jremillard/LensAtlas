"""Miniature camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0587, -0.0027886, -0.0033967, 0.0023869, 0.0041333, -0.01071, 0.0065592, -0.0013826),
    2: (99.0, -0.033428, 0.16582, -0.36048, 0.42642, -0.27333, 0.089771, -0.011919),
    3: (10.4572, -0.067983, 0.1995, -0.40651, 0.50872, -0.3132, 0.079458, -0.0037975),
    4: (0.6295, -0.040752, 0.10347, -0.20807, 0.52314, -0.57495, 0.39187, -0.14321),
    5: (-0.2391, -0.058896, -0.0141, 0.22755, -0.23721, 0.47904, -0.51711, 0.19075),
    6: (0.2905, -0.059838, -0.031427, 0.31046, -0.50639, 0.93694, -0.86918, 0.30455),
    7: (-26.3893, -0.026361, -0.024802, 0.0050872, 0.0090472, 0.081373, -0.13803, 0.064164),
    8: (3.023, -0.013557, -0.031356, 0.026269, -0.10057, 0.22236, -0.21842, 0.079468),
    9: (3.0693, 0.047887, -0.2163, 0.10809, 0.072765, -0.20034, 0.14711, -0.030779),
    10: (2.1295, 0.090525, -0.21704, 0.19143, -0.11743, 0.04803, -0.0075756, -0.0002293),
    11: (-0.4165, -0.0016458, 0.0056664, -0.0051422, 0.0035937, -0.00098724, 0.0001295, -7.4019e-06),
    12: (-50.591, -0.07018, 0.034466, -0.021261, 0.010294, -0.0030012, 0.00046854, -2.9708e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6876, 0.8242, 1.55),  # 1
    (119.2281, 0.03, None),
    (6.3234, 0.21, 1.67),
    (2.1685, 0.3337, None),
    (2.2113, 0.21, 1.55),  # 5
    (2.1353, 0.4785, None),
    (-8.5036, 0.3238, 1.65),
    (-3.9775, 0.899, None),
    (-2.517, 0.21, 1.55),
    (-3.7787, 0.8469, None),  # 10
    (-2.8349, 0.188, 1.55),
    (-13.1118, 0.3779, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3781, None),  # 14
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
