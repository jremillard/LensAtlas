"""Camera lens, 13 elements, 65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.316e-06, -1.036e-09, -7.878e-13, 1.079e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.551, None),  # 1
    (554.31, 4.31, 1.69901),
    (82.937, 7.67, None),
    (1539.9, 8.05, 1.80527),
    (-185.67, 4.67, 1.81605),  # 5
    (-188.36, 7.281, None),
    (52.33, 16.11, 1.61803),
    (11548.0, 0.11, None),
    (70.795, 4.2, 1.71743),
    (55.033, 2.534, None),  # 10
    (42.474, 4.27, 1.80527),
    (35.481, 7.82, 1.81605),
    (46.639, 4.79, None),
    (183.02, 4.2, 1.55839),
    (25.119, 9.8, None),  # 15
    (0.0, 9.71, None),
    (-23.041, 4.2, 1.65416),
    (39.525, 16.23, 1.61803),
    (-44.668, 0.35, None),
    (64.473, 10.02, 1.60303),  # 20
    (-240.57, 0.21, None),
    (466.39, 7.51, 1.60303),
    (-88.45271, 0.1, None),
    (91.728, 4.2, 1.81605),
    (27.982, 16.46, 1.61803),  # 25
    (-128.64, 39.014, None),  # 26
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
out["bf"] = focus(lens)
print(json.dumps(out))
