"""Infrared dot projector lens f/2.67, 3.18 mm, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 450.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.71997, 0.047212, -0.034382, -0.011875, -0.21859, 0.0),
    11: (-1.2333, 0.74741, 0.48696, 2.6394, -10.899, 0.0),
    12: (-1.51, -0.57898, 4.2559, 10.39, -179.34, 0.0),
    13: (-0.82492, 0.97433, 4.4853, 14.216, -77.275, 0.0),
    14: (1.8381, 1.1363, 2.2262, -4.0842, 2.828, 0.0),
    15: (-0.37006, -0.025393, -0.012615, 1.0175, -4.0036, 8.866),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.015, None),  # 1
    (0.0, 0.15, 1.451),
    (0.0, 0.015, None),
    (0.0, 0.15, 1.508),
    (0.0, 0.05, None),  # 5
    (0.0, 0.4, 1.525),
    (0.0, 0.05, None),
    (1.179, 0.58, 1.669),
    (2.78, 0.108, None),
    (0.974, 0.551, 1.618),  # 10
    (0.621, 0.591, None),
    (-0.681, 0.241, 1.641),
    (-0.743, 0.161, None),
    (-1.179, 0.58, 1.535),
    (-0.8, 0.19, None),  # 15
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
