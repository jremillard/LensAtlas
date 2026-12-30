"""Small camera lens, 4 elements, 4.34 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.030461, -0.057968, -0.0050086, 0.0),
    2: (1.2822, -0.03253, 0.00065877, 0.0),
    4: (-11.766, 0.025497, -0.011011, 0.0),
    5: (0.0, -0.013653, -0.024989, 0.0025114),
    6: (-0.8742, 0.24172, -0.031173, 0.011131),
    7: (-0.6172, 0.086272, 0.02573, 0.00012117),
    8: (-8.9329, 0.0013227, -7.7576e-05, 0.0),
    9: (-0.0, -0.00048201, -0.00036677, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30.0, 0.6, 1.5831),  # 1
    (-3.39, 0.05, None),
    (0.0, 0.05, None),
    (6.47, 0.63, 1.5256),
    (-118.66, 1.17, None),  # 5
    (-0.67, 0.5, 1.5839),
    (-1.15, 0.05, None),
    (2.34, 2.0, 1.5256),
    (146.49, 1.87, None),  # 9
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
