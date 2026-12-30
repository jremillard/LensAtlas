"""Camera lens, 8 elements, 6 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 7.26169e-05, -5.10959e-06, 4.38244e-08, -6.967612e-09),
    6: (0.0, 2.05935e-05, -1.04777e-06, 8.84156e-08, -2.25119e-09),
    14: (-26.92849, 0.000511073, -2.92185e-05, 7.49033e-07, -1.0628e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.824, 1.2, 1.48749),  # 1
    (6.6, 2.27, None),
    (11.856, 1.28, 1.51633),
    (5.0, 11.53, None),
    (18.323, 1.81, 1.6935),  # 5
    (-26.515, 4.31, None),
    (0.0, 4.61, None),
    (43.943, 1.99, 1.497),
    (-9.0, 1.0, 1.74077),
    (-32.779, 0.2, None),  # 10
    (19.707, 1.0, 1.69895),
    (9.972, 2.28, 1.603),
    (-36.934, 2.87, None),
    (15.45, 1.26, 1.51633),
    (37.405, 6.03, None),  # 15
    (0.0, 1.24, 1.5168),
    (0.0, 0.597608, None),  # 17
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
