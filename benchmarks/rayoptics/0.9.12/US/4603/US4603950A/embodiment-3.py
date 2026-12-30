"""Projection television lens, 133.18 mm F/1.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 531.0  # nm
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.857408e-08, -3.088194e-12, 1.494529e-15, -3.949006e-19),
    3: (0.0, -8.396169e-08, -8.889261e-12, -1.569215e-15, -1.548692e-19),
    6: (-3.5, -1.526258e-08, -3.35477e-11, 1.358833e-14, -2.310083e-18),
    7: (-1.0, -6.069569e-07, 3.456111e-10, -1.650687e-13, 2.463624e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (198.849, 10.0, 1.49397),  # 1
    (874.182, 44.0, None),
    (119.071, 10.0, 1.49397),
    (163.86, 48.0, None),
    (141.441, 22.0, 1.49397),  # 5
    (-152.328, 82.0, None),
    (-49.821, 6.0, 1.49397),
    (-1000.0, 5.0, None),
    (0.0, 10.0, 1.51953),  # 9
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
