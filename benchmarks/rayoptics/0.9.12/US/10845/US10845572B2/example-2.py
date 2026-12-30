"""Camera lens, 6 elements, 18.49 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000268967, -4.58263e-07, 4.00133e-07, -1.35475e-08, 3.17395e-10, -1.3671e-12),
    10: (0.0, 8.14051e-05, -5.35844e-06, 0.0, 0.0, 0.0, 0.0),
    11: (8.84476, 0.000457704, 2.52368e-06, 6.66033e-09, 3.97299e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.912, 0.8, 1.58313),  # 1
    (13.136, 2.36, None),
    (-21.409, 0.6, 1.6398),
    (8.362, 2.87, 1.883),
    (-24.803, 1.1, None),  # 5
    (0.0, 1.2, None),
    (13.834, 2.69, 1.883),
    (-8.699, 0.5, 1.68893),
    (11.805, 1.46, None),
    (-19.158, 1.0, 1.85135),  # 10
    (-19.589, 12.755, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.69949, None),  # 13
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
