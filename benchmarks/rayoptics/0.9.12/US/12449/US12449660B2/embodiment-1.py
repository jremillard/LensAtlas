"""Headset eyepiece, 3 elements, 25.45 to 24.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d17
    1: (4.73, 1.273),
    2: (0.3, 5.703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (6.4506, -7.7525e-05, 1.0226e-06, -1.0507e-08, 7.1622e-11, -2.9981e-13, 6.9916e-16, -6.7398e-19),
    3: (-24.258, -8.0096e-05, 4.7232e-07, -1.6122e-09, -3.9444e-12, 6.6104e-14, -2.546e-16, 3.6511e-19),
    9: (-21.561, 2.399e-07, -3.2009e-09, 3.7419e-13, 9.4705e-15, -7.5134e-18, -2.402e-20, 2.8501e-23),
    17: (-21.561, 2.399e-07, -3.2009e-09, 3.7419e-13, 9.4705e-15, -7.5134e-18, -2.402e-20, 2.8501e-23),
}  # fmt: skip


def rows(d3, d17):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 12.0, None),  # 1
        (68.053, 5.395, 1.544),
        (-148.198, d3, None),
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),  # 5
        (0.0, 0.1, 1.533),
        (0.0, 2.841, 1.645),
        (84.418, 9.226, 1.544),
        (-89.958, -9.226, "mirror"),
        (84.418, -2.841, 1.645),  # 10
        (0.0, -0.1, 1.533),
        (0.0, -0.1, 1.533),
        (0.0, 0.1, "mirror"),
        (0.0, 0.1, 1.533),
        (0.0, 2.841, 1.645),  # 15
        (84.418, 9.226, 1.544),
        (-89.958, d17, None),
        (0.0, 0.1, 1.533),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
