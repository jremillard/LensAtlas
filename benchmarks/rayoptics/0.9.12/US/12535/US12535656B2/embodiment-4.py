"""Infrared projection lens of three plastic lenses, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-51.445, -0.055663, -1.841, 11.465, -36.06, 57.461, -36.331),
    3: (1.3587, 0.054374, -0.18885, 0.41856, -0.37825, 0.31367, -0.028695),
    4: (-0.87136, 0.022623, -0.22477, 0.76076, -1.5153, 1.543, -0.52939),
    5: (-1.2023, 0.016711, -0.080653, 0.1137, -0.099076, 0.04139, -0.0063165),
    6: (-12.503, 0.037027, -0.01323, 0.00055997, 0.00082735, -0.00018717, 1.1111e-05),
    7: (14.67, -0.042335, 0.035871, -0.017626, 0.0048989, -0.00069824, 3.9674e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.252, None),  # 1
    (-3.22, 0.553, 1.6186),
    (-1.567, 0.604, None),
    (-0.7, 0.941, 1.6186),
    (-1.075, 0.043, None),  # 5
    (4.083, 1.525, 1.6186),
    (-9.406, 2.42, None),  # 7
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
out["image"] = focus(lens)
print(json.dumps(out))
