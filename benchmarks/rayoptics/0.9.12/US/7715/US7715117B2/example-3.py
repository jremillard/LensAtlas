"""Wide-angle lens, 12 elements, 24.55 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.72766e-06, -1.54205e-08, 2.34607e-11, -6.75849e-14),
    21: (0.0, -1.10021e-05, -3.10945e-09, -6.17052e-12, -1.02038e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.063, 2.994, 1.83481),  # 1
    (27.01, 7.815, None),
    (68.21, 3.0, 1.58313),
    (24.275, 7.599, None),
    (108.731, 4.852, 1.883),  # 5
    (-108.705, 1.526, None),
    (-66.658, 2.5, 1.497),
    (32.662, 7.321, 1.83481),
    (-172.465, 8.84, None),
    (547.204, 5.324, 1.83481),  # 10
    (-27.839, 1.9, 1.65412),
    (29.617, 0.875, None),
    (25.336, 5.618, 1.497),
    (-411.804, 4.09, None),
    (0.0, 6.627, None),  # 15
    (-17.992, 3.205, 1.804),
    (-16.912, 2.15, 1.80518),
    (-67.13, 0.25, None),
    (86.485, 8.071, 1.618),
    (-29.407, 0.25, None),  # 20
    (-231.324, 5.3, 1.804),
    (-37.889, 38.009, None),  # 22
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
