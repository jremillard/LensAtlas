"""Camera lens, 8 elements, 26.06 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.46254e-05, -5.56469e-07, 5.71488e-09, -1.90619e-10),
    14: (0.0, 0.000130813, -3.50965e-07, 5.51796e-08, -7.69857e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.718, 2.85, 1.854),  # 1
    (28.191, 0.7, 1.7888),
    (7.936, 2.26, None),
    (-23.765, 0.7, 1.56732),
    (55.698, 0.1, None),  # 5
    (20.822, 0.6, 1.68893),
    (11.777, 1.83, 1.883),
    (-139.566, 1.2, None),
    (0.0, 1.2, None),
    (27.121, 2.36, 1.734),  # 10
    (-8.707, 0.6, 1.54814),
    (36.884, 1.1, None),
    (-18.0, 1.0, 1.861),
    (-25.049, 14.581, None),
    (0.0, 1.4, 1.51633),  # 15
    (0.0, 0.76, None),  # 16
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
