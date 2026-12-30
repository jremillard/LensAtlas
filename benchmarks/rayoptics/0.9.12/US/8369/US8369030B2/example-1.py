"""Camera lens, 8 elements, 6.02 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.45, -0.000325734, -9.32912e-06, 7.29745e-08, -6.48034e-09),
    14: (0.0, -0.000292559, 2.21131e-06, -1.61322e-07, 2.26618e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.698, 1.2, 1.497),  # 1
    (8.1, 2.22, None),
    (17.5, 1.2, 1.51633),
    (5.063, 9.6, None),
    (18.344, 1.71, 1.83481),  # 5
    (-85.084, 6.68, None),
    (0.0, 3.5, None),
    (0.0, 2.27, 1.497),
    (-7.572, 1.0, 1.72151),
    (-20.507, 0.2, None),  # 10
    (12.858, 1.0, 1.65412),
    (8.287, 3.03, 1.497),
    (-26.318, 3.75, None),
    (17.173, 1.5, 1.51633),
    (107.573, 6.38, None),  # 15
    (0.0, 1.5, 1.5),
    (0.0, 0.6, None),  # 17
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
