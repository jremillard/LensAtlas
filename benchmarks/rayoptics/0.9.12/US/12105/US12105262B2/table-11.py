"""Camera lens, 5 elements, 16.5762 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.009, -0.0005525, -8.772e-06, -1.071e-07, -4.434e-09, -3.056e-11),
    2: (0.329, -0.0006123, -1.503e-05, -1.105e-07, -1.837e-08, 3.377e-10),
    9: (8.133, -0.000536, -1.696e-05, 1.177e-06, -8.28e-08, 1.378e-09),
    10: (20.075, -0.0007785, -9.9e-06, 5.759e-07, -2.632e-08, 5.456e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5151, 2.0, 1.59),  # 1
    (6.7016, 1.4674, None),
    (0.0, 6.814, None),
    (38.6, 3.9, 1.62),
    (-13.897, 0.1, None),  # 5
    (9.53, 3.27, 1.62),
    (-57.64, 3.6, 1.73),
    (7.2, 2.6144, None),
    (47.3541, 4.49, 1.68),
    (37.8246, 1.0, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.2548, None),  # 12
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
