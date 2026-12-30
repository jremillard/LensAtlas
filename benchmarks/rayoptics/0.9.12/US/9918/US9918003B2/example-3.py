"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-15.1839, 0.000601752, 2.86999e-05),
    2: (1.9651, -0.000386322, -1.66133e-05),
    3: (22.761, -0.000892074, -0.000683728),
    4: (-7.29708, -0.00623057, -0.000169117),
    5: (-0.967598, -0.0076825, -0.00025746),
    6: (-4.96656, 0.000715623, 8.72707e-06),
    8: (-0.604476, -0.00154465, 0.000257992),
    9: (-1.00603, -0.00223851, -9.07492e-05),
    10: (-35.5816, 7.39878e-05, -0.000405799),
    11: (3.15494, -0.00545664, 4.2781e-05),
    12: (-10.9737, -0.00417651, 0.00030353),
    13: (-18.9271, 0.00328962, 0.000101426),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-278.039, 1.15, 1.6968),  # 1
    (6.0, 2.75, None),
    (-13.838, 1.55, 1.5924),
    (-4.335, 0.5, None),
    (5.392, 0.8, 1.80518),  # 5
    (3.393, 0.43, None),
    (0.0, 1.56, None),
    (-20.462, 1.2, 1.64),
    (-3.385, 0.59, None),
    (11.995, 1.65, 1.5924),  # 10
    (-11.271, 1.37, None),
    (-9.279, 1.0, 1.84666),
    (9.946, 3.451054, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
