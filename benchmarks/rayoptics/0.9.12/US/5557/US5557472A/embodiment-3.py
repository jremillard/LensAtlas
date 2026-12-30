"""Camera lens, 8 elements, 12.3 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -4.7153e-05, -3.9021e-07, 6.1389e-10, -4.1184e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.568, 5.52, 1.834),  # 1
    (-793.963, 0.42, None),
    (68.425, 2.05, 1.48749),
    (22.481, 1.73, None),
    (-2053.281, 2.48, 1.51633),  # 5
    (8.157, 4.12, None),
    (-7.569, 2.97, 1.84666),
    (-11.432, 4.04, None),
    (-42.945, 2.0, 1.84666),
    (17.629, 8.62, 1.741),  # 10
    (-19.861, 0.1, None),
    (15.682, 10.0, 1.51633),
    (-285.637, 2.05, None),
    (16.798, 6.12, 1.59015),
    (-99.641, 5.0, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, -0.008081, None),  # 17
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
