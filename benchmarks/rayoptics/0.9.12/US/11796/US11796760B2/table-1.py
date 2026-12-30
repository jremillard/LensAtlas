"""Camera lens, 7 elements, 19 mm, f/3.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.66498, 0.00029, 0.0, 0.0, 0.0, 0.0),
    6: (-2.29482, 0.00075, -2e-05, 0.0, 0.0, 0.0),
    7: (23.17055, -0.00145, 0.00012, 0.0, 0.0, 0.0),
    8: (0.0599, -0.00327, 2e-05, -1e-05, 0.0, 0.0),
    9: (0.06127, -0.00276, 0.0002, -1e-05, 0.0, 0.0),
    10: (-2.70287, -0.00298, 0.00031, -2e-05, 0.0, 0.0),
    11: (3.07508, -0.00267, -5e-05, 4e-05, -1e-05, 0.0),
    12: (-0.07208, -0.00583, 0.00036, 0.00011, 2e-05, -1e-05),
    13: (-1.03685, -0.00551, 0.00025, 8e-05, 1e-05, 0.0),
    14: (-8.4343, -0.00366, 0.0, 3e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 6.3, 1.723),
    (0.0, 6.3, 1.723),
    (0.0, 9.0, None),
    (4.98, 2.121, 1.534),  # 5
    (-11.61, 0.1, None),
    (-62.32, 1.232, 1.615),
    (4.14, 1.442, None),
    (4.85, 1.109, 1.671),
    (23.1, 0.1, None),  # 10
    (14.73, 0.5, 1.615),
    (3.27, 1.505, None),
    (6.12, 0.899, 1.544),
    (12.25, 8.403, None),
    (0.0, 0.21, 1.519),  # 15
    (0.0, 0.379, None),  # 16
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
