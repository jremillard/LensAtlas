"""Camera lens, 7 elements, 7.9832 mm, f/1.616. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    13: (199.9985, -0.0021288, 1.4711e-05, -4.2413e-06, -4.4005e-08, 7.2442e-08, -5.9477e-09, -8.8104e-11, 2.36792e-11, -6.28831e-13),
    14: (200.007, -0.0018317, -6.1645e-05, 1.4615e-05, -1.7407e-06, 1.0371e-07, -1.5833e-09, -1.521e-10, 8.20394e-12, -1.21591e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.7827, 1.5, 1.57),  # 1
    (6.1348, 3.8709, None),
    (-8.2394, 1.0, 1.66),
    (15.4081, 1.7962, None),
    (29.3615, 4.4049, 1.57),  # 5
    (-10.1707, 0.0999, None),
    (12.8038, 3.6378, 1.91),
    (38.0283, 5.1905, None),
    (0.0, -0.4633, None),
    (11.6272, 5.0515, 1.7),  # 10
    (-7.9302, 1.5018, 1.95),
    (-75.3443, 3.0251, None),
    (101.912, 2.8009, 1.59),
    (256.5227, 0.86, None),
    (0.0, 0.5, 1.52),  # 15
    (0.0, 1.6, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.1253, None),  # 18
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
