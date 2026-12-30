"""Projection lens with an image inside, 31 elements, 5.671 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 52
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (4.0, 1.419e-05, -1.338e-08, 1.4419e-11, 1.0192e-14, 0.0),
    36: (0.0, 3.6862e-05, -7.3855e-08, 1.9915e-10, -4.0464e-13, 2.7756e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.15, 3.9, 1.70154),  # 1
    (35.17, 9.66, None),
    (51.967, 2.7, 1.91082),
    (25.12, 6.186, None),
    (51.907, 4.995, 1.8061),  # 5
    (20.555, 11.758, None),
    (98.085, 1.911, 1.91082),
    (22.896, 12.449, None),
    (-19.225, 1.543, 1.84666),
    (-169.586, 7.815, None),  # 10
    (-42.759, 6.424, 1.91082),
    (-31.993, 0.306, None),
    (-220.507, 9.357, 1.68893),
    (-38.368, 0.314, None),
    (102.961, 5.66, 1.91082),  # 15
    (-868.348, 48.673, None),
    (46.99, 1.105, 1.8061),
    (23.679, 2.851, None),
    (31.136, 5.883, 1.437),
    (-72.722, 0.371, None),  # 20
    (36.206, 5.379, 1.437),
    (-129.617, 1.428, None),
    (153.818, 1.202, 1.834),
    (23.66, 4.186, None),
    (44.586, 6.304, 1.437),  # 25
    (-47.447, 0.316, None),
    (68.826, 7.587, 1.437),
    (-25.116, 0.637, None),
    (-37.216, 1.329, 1.8061),
    (-436.573, 0.304, None),  # 30
    (24.8, 7.541, 1.437),
    (-59.815, 0.988, None),
    (-595.178, 1.544, 1.90366),
    (18.585, 12.27, None),
    (-113.222, 5.232, 1.8086),  # 35
    (-26.716, 7.316, None),
    (131.699, 5.594, 1.80809),
    (-64.13, 8.0, None),
    (0.0, 19.818, None),
    (-32.209, 5.126, 1.5168),  # 40
    (-21.987, 0.3, None),
    (-123.91, 1.4, 1.65844),
    (32.557, 7.348, None),
    (-149.7, 7.035, 1.91082),
    (-28.873, 22.495, None),  # 45
    (-52.098, 3.954, 1.48749),
    (-22.931, 12.425, None),
    (-16.171, 1.333, 1.80518),
    (-27.62, 0.992, None),
    (-261.933, 4.657, 1.53775),  # 50
    (-20.269, 2.0, None),
    (0.0, 3.477, None),
    (-20.575, 1.153, 1.6727),
    (76.371, 1.556, None),
    (42.084, 5.467, 1.437),  # 55
    (-25.774, 0.3, None),
    (88.941, 4.475, 1.59522),
    (-51.212, 6.928, None),
    (-22.525, 1.237, 1.7433),
    (86.445, 3.365, None),  # 60
    (-521.95, 6.792, 1.53775),
    (-26.875, 0.3, None),
    (95.796, 6.249, 1.80518),
    (-63.072, 11.5, None),
    (0.0, 2.0, 1.5168),  # 65
    (0.0, 7.5, None),
    (0.0, 23.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 1.1, 1.48749),
    (0.0, 0.7, None),  # 70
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
