"""Camera lens, 11 elements, 12.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9181, 2.2158e-05, 1.727e-08, 1.0768e-10, 0.0),
    14: (-2.876, 9.1181e-06, 1.1697e-08, -3.2446e-12, 2.1853e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.6504, 4.0, 1.7725),  # 1
    (14.0282, 22.94977, None),
    (79.9189, 2.0, 1.804),
    (20.1501, 1.5, None),
    (41.1144, 7.2206, 1.54814),  # 5
    (-12.9519, 2.0, 1.7725),
    (312.8052, 0.15, None),
    (55.6171, 7.8101, 1.80518),
    (-42.3338, 7.34522, None),
    (0.0, 3.83282, None),  # 10
    (-60.8936, 2.0, 1.80518),
    (210.3818, 2.0, None),
    (-103.2315, 3.4446, 1.788),
    (-43.3899, 0.3248, None),
    (355.8635, 5.9879, 1.497),  # 15
    (-38.2367, 0.15, None),
    (-447.6224, 5.4317, 1.60311),
    (-40.0638, 0.15, None),
    (-283.3681, 2.0, 1.80518),
    (35.6465, 9.0405, 1.60311),  # 20
    (-33.7007, 30.0, None),
    (0.0, 4.2, 1.51633),
    (0.0, 2.5069, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[20:-1])
print(json.dumps(out))
