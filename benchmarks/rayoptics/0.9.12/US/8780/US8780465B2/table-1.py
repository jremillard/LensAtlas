"""Miniature camera lens, 5 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0084, -0.0041, 0.0154, -0.0025, 0.0),
    2: (0.0, -0.0191, 0.0759, -0.0445, 0.0, 0.0),
    3: (0.0, -0.1486, 0.2118, -0.1457, 0.0, 0.0),
    4: (0.0, -0.2033, 0.2187, -0.1079, -0.0016, 0.0),
    5: (0.0, -0.0914, 0.0289, -0.061, 0.1737, -0.0957),
    6: (0.0, -0.0232, -0.0057, -0.0711, 0.1253, -0.0467),
    7: (0.0, -0.0983, -0.0359, -0.0534, 0.1083, -0.0121),
    8: (-1.0, 0.2995, -0.5557, 0.7744, -0.7865, 0.5168),
    9: (0.0, -0.0941, -0.0209, 0.0523, -0.0267, 0.0058),
    10: (-7.416, -0.0918, 0.0364, -0.0124, 0.0029, -0.0004),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.848, 0.62, 1.543),  # 1
    (23.379, 0.08, None),
    (6.605, 0.36, 1.635),
    (1.729, 0.18, None),
    (3.287, 0.48, 1.543),  # 5
    (-16.575, 0.52, None),
    (-2.149, 0.72, 1.543),
    (-0.877, 0.15, None),
    (50.0, 0.5, 1.543),
    (1.114, 0.5, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.777567, None),  # 12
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
