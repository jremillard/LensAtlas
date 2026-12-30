"""Camera lens, 7 elements, 25.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (2.33367, -0.00010755, -4.8804e-07, -4.1467e-09, -1.1084e-12, -2.7718e-13),
    13: (-0.45715, 0.00010513, 3.1308e-08, 1.3567e-09, -4.6189e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-24.638, 1.0, 1.8467),  # 1
    (-56.773, 0.1, None),
    (23.646, 1.99, 1.883),
    (-51.2484, 0.1, None),
    (0.0, 5.06, None),  # 5
    (-11.21, 0.8, 1.7174),
    (22.009, 3.26, 1.883),
    (-14.557, 3.69, None),
    (-24.916, 1.1, 1.85135),
    (-34.428, 2.35, None),  # 10
    (-32.004, 3.41, 1.83481),
    (-13.2031, 4.2, None),
    (-9.0181, 1.2, 1.68893),
    (-21.6262, 6.5, None),
    (0.0, 1.3, 1.5168),  # 15
    (0.0, 0.675863, None),  # 16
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
