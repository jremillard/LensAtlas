"""Wide-angle lens, 14 elements, 1 mm, f/4.937. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.32272, -38.786, 638.12, -10643.0),
    13: (0.0, 1.39282, 36.356, -720.12, 15382.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4832, 0.1016, 1.6433),  # 1
    (0.6274, 0.0773, None),
    (1.423, 0.0323, 1.755),
    (0.3337, 0.1054, None),
    (0.4398, 0.0836, 1.8807),  # 5
    (1.2063, 0.0523, None),
    (2.051, 0.0378, 1.6129),
    (0.1739, 0.0884, 1.5567),
    (1.0724, 0.0189, 1.7755),
    (3.1058, 0.0243, 1.7847),  # 10
    (18.287219, 0.0204, None),
    (0.0, 0.0417, None),
    (5.439394, 0.0243, 1.7847),
    (-3.1058, 0.0189, 1.8807),
    (-1.0724, 0.0938, 1.5567),  # 15
    (-0.1739, 0.0323, 1.6129),
    (-2.051, 0.0709, None),
    (-1.9043, 0.0852, 1.8807),
    (-0.4931, 0.2229, None),
    (-0.3584, 0.0323, 1.7885),  # 20
    (-1.1833, 0.0018, None),
    (-1.1792, 0.126, 1.6433),
    (-1.2623, 0.3225, None),  # 23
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
