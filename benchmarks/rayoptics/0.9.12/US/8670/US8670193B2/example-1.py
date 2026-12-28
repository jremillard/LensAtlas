"""US8670193B2/example-1: camera lens, 12 elements, 51.7 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 51.7 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    20: (0.0, -1.680935e-06, 1.974577e-09, -4.462444e-12, -1.904203e-15, 1.377903e-17),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (223.8486, 2.32, (1.56883, 56.36)),  # 1
    (44.7577, 21.39, None),
    (88.1828, 3.51, (1.816, 46.62)),
    (1228.5981, 2.4, (1.5927, 35.31)),
    (236.3357, 9.85, None),  # 5
    (90.1801, 5.0, (1.7725, 49.6)),
    (-1662.6736, 0.15, None),
    (36.0925, 10.3, (1.816, 46.62)),
    (-813.5864, 0.51, None),
    (-607.1973, 2.2, (1.72047, 34.7)),  # 10
    (25.8091, 6.77, None),
    (0.0, 3.88, None),  # 12: stop
    (-46.7115, 1.9, (1.738, 32.26)),
    (34.467, 1.59, (1.62898, 19.35)),
    (51.2951, 10.8, (1.816, 46.62)),  # 15
    (-33.8333, 0.2, None),
    (-33.306, 1.8, (1.72047, 34.7)),
    (45.5544, 7.0, (1.816, 46.62)),
    (-84.2793, 0.15, None),
    (191.2213, 3.8, (1.816, 46.62)),  # 20
    (-106.1784, 42.3, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
