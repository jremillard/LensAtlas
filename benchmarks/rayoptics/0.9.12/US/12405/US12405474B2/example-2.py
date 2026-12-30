"""Headset eyepiece, 3 elements, 17.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.88  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.94169e-05, 4.86428e-08, -2.17267e-10, 0.0),
    4: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    5: (-16.3982, -6.66421e-06, 2.06294e-08, -7.47409e-11, 4.55146e-14),
    6: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    8: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    9: (-16.3982, -6.66421e-06, 2.06294e-08, -7.47409e-11, 4.55146e-14),
    10: (0.0, -5.94358e-05, 1.30329e-07, -1.52999e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 13.0, None),  # 1
    (-126.777, 2.0, 1.635),
    (0.0, 2.58, None),
    (142.148, 7.13, 1.544),
    (-58.915, -7.13, "mirror"),  # 5
    (142.148, -2.58, None),
    (0.0, 2.58, "mirror"),
    (142.148, 7.13, 1.544),
    (-58.915, 2.5, 1.607),
    (933.545, 1.84, None),  # 10
    (0.0, 0.7, 1.5168),
    (0.0, 0.0, None),  # 12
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
