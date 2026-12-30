"""Camera lens, 6 elements, 4.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.209, -0.013, 0.0, -0.029, 0.005, 0.017),
    2: (0.0, -0.16, 0.378, -0.622, 0.533, -0.223),
    3: (0.0, -0.288, 0.607, -0.814, 0.62, -0.191),
    4: (0.567, -0.208, 0.386, -0.436, 0.251, -0.022),
    5: (-6.264, -0.087, 0.064, -0.071, -0.032, 0.0),
    6: (1.931, -0.081, -0.007, 0.018, -0.03, 0.0),
    7: (0.0, -0.068, -0.002, -0.162, 0.375, -0.254),
    8: (0.0, -0.004, -0.001, -0.09, 0.137, -0.05),
    9: (-5.285, 0.011, -0.008, -0.013, 0.047, -0.044),
    10: (-5.84, -0.066, 0.045, 0.01, -0.009, -0.004),
    11: (-6.322, -0.18, 0.082, -0.021, 0.003, 0.0),
    12: (-4.217, -0.079, 0.026, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5876, 0.546, 1.546),  # 1
    (28.2697, 0.1, None),
    (3.2326, 0.282, 1.639),
    (1.6274, 0.305, None),
    (7.0777, 0.28, 1.546),  # 5
    (4.5532, 0.12, None),
    (12.4861, 0.463, 1.546),
    (-3.8661, 0.32, None),
    (-1.1565, 0.36, 1.641),
    (-1.483, 0.102, None),  # 10
    (2.4612, 1.029, 1.546),
    (1.7573, 0.223, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.573, None),  # 14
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
