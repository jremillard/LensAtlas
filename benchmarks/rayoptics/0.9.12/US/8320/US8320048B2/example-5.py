"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0335914, -0.00188913, 8.87693e-05, -6.99848e-05, 9.46003e-06, -2.07275e-06, 8.57055e-07, -1.48805e-07, 1.09866e-08, -2.90649e-10),
    2: (-1.0, 0.01773, 0.00459329, -0.000911225, -3.11391e-05, 4.78513e-06, 1.81631e-07, 2.92057e-07, -6.42046e-08, 4.69994e-09, -1.16483e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.89, 1.38, 1.491),  # 1
    (-11.401, 2.42, None),
    (135.012, 0.45, 1.804),
    (3.791, 7.13, None),
    (0.0, 0.69, None),  # 5
    (21.734, 2.16, 1.8467),
    (-4.436, 0.05, None),
    (-3.466, 0.63, 1.804),
    (2.102, 2.41, 1.5174),
    (-4.642, 0.87, None),  # 10
    (11.342, 1.63, 1.4875),
    (-3.961, 0.11, None),
    (9.301, 0.32, 1.8467),
    (2.679, 1.89, 1.5891),
    (-10.65, 4.84, None),  # 15
    (0.0, 0.35, 1.4875),
    (0.0, -0.005938023, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
