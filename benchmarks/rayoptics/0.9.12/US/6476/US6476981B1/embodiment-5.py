"""Projection television lens with plastic aspheres, 11.79 mm F/3, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (37.07323, 3.466149e-05, -8.559092e-08, 1.234039e-10, -6.162899e-14, -1.299142e-17, 2.139878e-20),
    2: (-4.342745, 3.812919e-05, -1.315087e-07, 2.409289e-10, -1.647443e-13, -1.138081e-18, 3.171298e-20),
    17: (-98.6391, 4.194747e-06, -1.523829e-07, -2.141446e-10, 2.682498e-12, -9.288939e-15, 1.209083e-17),
    18: (-5.714724, 6.472698e-06, -5.681415e-08, -5.013798e-10, 3.27029e-12, -8.951631e-15, 9.159071e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-601.8854, 4.0, 1.491),  # 1
    (520.4573, 0.2703166, None),
    (40.02822, 2.1, 1.804),
    (22.41336, 10.15046, None),
    (498.9752, 5.784902, 1.712995),  # 5
    (32.25873, 14.10595, None),
    (264.9808, 16.99993, 1.816),
    (698.9414, 15.89897, None),
    (36.24176, 3.0, 1.80518),
    (543.6698, 8.3939, None),  # 10
    (0.0, 15.38992, None),
    (-22.58841, 1.544061, 1.846658),
    (22.58841, 6.6, 1.804),
    (-59.80308, 1.892749, None),
    (41.59889, 8.0, 1.8042),  # 15
    (-43.25921, 0.4108565, None),
    (83.96508, 3.0, 1.491),
    (-180.2816, 5.05, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.562694, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
