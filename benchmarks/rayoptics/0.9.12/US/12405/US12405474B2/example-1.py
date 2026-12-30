"""Headset eyepiece, 2 elements, 16.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.84  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.48059e-07, -3.09602e-08, -1.86005e-10, 0.0),
    3: (0.0, 1.1042e-05, -1.23159e-08, 0.0, 0.0),
    5: (-1.13788, -1.09601e-06, -1.7515e-10, -2.63639e-12, 4.72911e-15),
    7: (0.0, 1.1042e-05, -1.23159e-08, 0.0, 0.0),
    9: (-1.13788, -1.09601e-06, -1.7515e-10, -2.63639e-12, 4.72911e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 14.0, None),  # 1
    (-39.352, 2.0, 1.661),
    (-66.497, 1.89, None),
    (0.0, 7.83, 1.492),
    (-39.361, -7.83, "mirror"),  # 5
    (0.0, -1.89, None),
    (-66.497, 1.89, "mirror"),
    (0.0, 7.83, 1.492),
    (-39.361, 1.45, None),
    (0.0, 0.7, 1.51633),  # 10
    (0.0, 0.0, None),  # 11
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["bf"] = focus(lens)
print(json.dumps(out))
