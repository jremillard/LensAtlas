"""Camera lens, 4 elements, 4.66 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.42352, 0.0014799, 0.0029845, -0.0037511, 0.0, 0.0),
    2: (-8.7426, -0.011864, -0.020725, 0.009042, 0.0, 0.0),
    4: (5.3912, -0.0085329, -0.037468, 0.077046, 0.0, 0.0),
    5: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-32.84, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-2.9748, -0.069995, 0.023489, -0.0048834, 2.4773e-05, 0.00019653),
    8: (-18.687, -0.04085, 0.013255, -0.0022647, 0.00014861, -2.7003e-06),
    9: (-5.4074, -0.037739, 0.0081004, -0.001147, 7.0957e-05, -1.7831e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.552, 1.0, 1.58913),  # 1
    (18.403, 0.27, None),
    (0.0, 0.53, None),
    (-2.445, 0.7, 1.583),
    (-10.293, 0.12, None),  # 5
    (-6.143, 1.4, 1.5318),
    (-1.162, 0.1, None),
    (4.026, 0.83, 1.583),
    (1.237, 0.8, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.7547628, None),  # 11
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
