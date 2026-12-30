"""Infrared dot projector lens f/2.27, 3.37 mm, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.17  # no value depends on it
DISTANCE = 750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.80657, 0.097927, 0.11778, -0.22499, 0.15963, 0.0),
    9: (-1.0344, 0.46246, 0.47638, -0.78147, -2.6611, 0.0),
    10: (2.3492, 0.23136, -0.92273, 5.96, -36.641, 0.0),
    11: (6.0667, 0.92604, -0.40008, 13.094, -45.088, 35.79),
    12: (0.87916, 0.48035, -0.37909, 5.5325, -11.663, 7.3283),
    13: (0.00055992, 0.053849, 0.062744, 0.11271, 0.015834, 1.2636),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.019, None),  # 1
    (0.0, 0.325, 1.451),
    (0.0, 0.019, None),
    (0.0, 0.413, 1.508),
    (0.0, 0.1, None),  # 5
    (1.875, 0.75, 1.966),
    (4.849, 0.063, None),
    (0.836, 0.405, 1.634),
    (0.566, 0.738, None),
    (-1.932, 0.263, 1.634),  # 10
    (-2.288, 0.283, None),
    (-1.659, 0.625, 1.535),
    (-0.876, 0.25, None),  # 13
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
