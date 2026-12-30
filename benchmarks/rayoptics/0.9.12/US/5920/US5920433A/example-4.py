"""Camera lens, 11 elements, 22.98 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.80344, 2.93679e-06, -8.25623e-10, 3.22479e-13, -3.01715e-17),
    18: (-33.5166, -4.13775e-06, -1.35342e-09, 1.94824e-13, -2.08866e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (106.54, 3.2, 1.49171),  # 1
    (25.268, 24.24, None),
    (31.382, 2.0, 1.51633),
    (22.388, 10.11, None),
    (-86.009, 2.0, 1.60311),  # 5
    (336.619, 5.25, None),
    (48.817, 6.43, 1.84666),
    (-999.799, 10.08, None),
    (-103.7, 5.51, 1.834),
    (-41.59, 9.99, None),  # 10
    (-26.867, 2.5, 1.84666),
    (47.4, 17.92, 1.6968),
    (-45.053, 0.21, None),
    (60.6, 15.62, 1.60311),
    (-270.988, 1.54, None),  # 15
    (137.314, 8.95, 1.60311),
    (-211.88, 13.67, None),
    (150.57, 9.05, 1.49171),
    (-56.877, 2.9, None),
    (-41.499, 2.5, 1.51633),  # 20
    (-68.599, 22.32084, None),  # 21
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
