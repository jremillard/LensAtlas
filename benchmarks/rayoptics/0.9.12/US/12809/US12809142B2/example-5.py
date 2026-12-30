"""Headset eyepiece, 6 elements, 13.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.69  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.86898e-08, -9.99204e-09, 6.36425e-11, -2.20795e-13, 2.88649e-16),
    10: (0.0, 7.86898e-08, -9.99204e-09, 6.36425e-11, -2.20795e-13, 2.88649e-16),
    11: (0.0, -0.000114287, 5.91339e-07, -2.28815e-09, 5.16921e-12, -5.1121e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (-37.898, 0.2, 1.49),
    (-37.698, 0.1, 1.51),
    (-37.598, 0.2, 1.58),
    (-37.398, 6.5, 1.54),  # 5
    (-24.733, -6.5, "mirror"),
    (-37.398, -0.2, 1.58),
    (-37.598, 0.2, "mirror"),
    (-37.398, 6.5, 1.54),
    (-24.733, 2.0, 1.64),  # 10
    (-1305.271, 0.5, None),
    (0.0, 0.2, 1.58),
    (0.0, 0.2, 1.49),
    (0.0, 0.76, None),
    (44.66, 0.7, 1.51633),  # 15
    (43.96, 0.0, None),  # 16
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
out["bf"] = focus(lens)
print(json.dumps(out))
