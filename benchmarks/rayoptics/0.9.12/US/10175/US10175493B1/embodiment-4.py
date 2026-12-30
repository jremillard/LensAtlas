"""Infrared dot projector lens f/2.22, 3.24 mm, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 720.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.066711, 0.0054775, 0.00070765, -0.032892, -0.029521),
    9: (-0.17888, 0.19525, 0.36445, -0.01747, 0.0),
    10: (1.2865, -0.13965, 5.3128, -13.691, 0.0),
    11: (-0.70351, 0.9558, 2.9201, 3.3662, -20.5),
    12: (-4.8663, 0.61009, 1.7571, -3.6877, 1.8328),
    13: (-0.25812, 0.15708, -0.067566, -0.0071546, 0.89221),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.018, None),  # 1
    (0.0, 0.312, 1.451),
    (0.0, 0.018, None),
    (0.0, 0.396, 1.508),
    (0.0, 0.096, None),  # 5
    (1.38, 0.607, 1.669),
    (3.314, 0.06, None),
    (0.931, 0.524, 1.618),
    (0.688, 0.688, None),
    (-0.848, 0.36, 1.618),  # 10
    (-0.726, 0.161, None),
    (-0.899, 0.6, 1.618),
    (-0.917, 0.241, None),  # 13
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
