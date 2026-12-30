"""Camera lens, 9 elements, 6 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.40687, -0.000360864, -2.38402e-05, 6.28983e-07, -2.42525e-08),
    16: (0.0, -0.000401894, 3.25574e-06, -2.4148e-07, 3.20689e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.683, 1.2, 1.48749),  # 1
    (7.43, 2.64, None),
    (16.0, 1.2, 1.51633),
    (4.763, 3.85, None),
    (25.619, 1.42, 1.83481),  # 5
    (127.934, 8.75, None),
    (32.911, 1.59, 1.66672),
    (-23.844, 0.7, None),
    (0.0, 5.16, None),
    (13.187, 2.36, 1.497),  # 10
    (-10.11, 1.0, 1.72047),
    (-19.398, 0.5, None),
    (30.091, 1.65, 1.7552),
    (8.0, 1.49, 1.497),
    (15.165, 1.2, None),  # 15
    (13.879, 2.0, 1.51633),
    (-31.006, 6.96, None),
    (0.0, 1.24, 1.5168),
    (0.0, 0.599798, None),  # 19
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
