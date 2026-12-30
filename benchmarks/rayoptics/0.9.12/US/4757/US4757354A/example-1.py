"""Mirror and lens projection system for 193 nm, reduction 5 times, F/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 496.84  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.45e-08, 3.2e-13, 0.0, 0.0),
    10: (0.0, 2.4233e-07, 2.2897e-11, 1.6851e-15, -1.3901e-19),
    11: (0.0, 1.9573e-09, 1.1446e-12, 2.3025e-16, -6.002e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (232.659, 13.027, 1.560769),  # 1
    (-1307.074, 17.669, None),
    (-217.552, 7.682, 1.560769),
    (222.203, 48.397, None),
    (0.0, 9.768, 1.560769),  # 5
    (-209.132, 0.163, None),
    (732.966, 5.024, 1.560769),
    (0.0, 0.8, None),
    (0.0, 5.028, 1.560769),
    (0.0, 90.426, None),  # 10
    (-90.426, -24.556, "mirror"),
    (-65.869, 55.411, "mirror"),  # 12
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
