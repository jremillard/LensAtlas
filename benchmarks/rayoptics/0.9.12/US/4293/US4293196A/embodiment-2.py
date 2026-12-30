"""Projection lens for a television set, 3 thin plastic elements with Fresnel surfaces, 257 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.68271e-08, -5.07704e-11, 9.35965e-15, -1.1486e-18),
    4: (0.0, -1.13048e-06, 7.14417e-11, 7.82762e-15, -6.72932e-18),
    6: (0.0, 8.8258e-07, -1.54914e-10, 1.63684e-14, -7.48399e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.49887, 2.286, 1.491),  # 1
    (137.05078, 71.68642, None),
    (0.0, 64.8589, None),
    (-196.36142, 2.286, 1.491),
    (-70.29196, 21.82114, None),  # 5
    (-711.96762, 2.286, 1.491),
    (337.6295, 204.602, None),  # 7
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
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
