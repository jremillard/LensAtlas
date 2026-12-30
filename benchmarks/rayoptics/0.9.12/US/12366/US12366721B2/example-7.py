"""Camera lens, 7 elements, 23.42 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.0871e-05, -4.27926e-07, -1.04734e-08, -1.48266e-10),
    13: (0.0, 0.000188752, 9.04904e-07, 8.62046e-08, -1.22399e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.393, 2.12, 1.8208),  # 1
    (14.35, 0.7, 1.69895),
    (7.44, 1.92, None),
    (-29.751, 0.7, 1.64769),
    (22.787, 0.1, None),  # 5
    (14.677, 2.29, 1.883),
    (-191.434, 1.2, None),
    (0.0, 1.2, None),
    (17.856, 2.86, 1.881),
    (-8.223, 0.6, 1.6727),  # 10
    (21.102, 1.3, None),
    (-18.0, 1.0, 1.88202),
    (-22.111, 13.94, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.700312, None),  # 15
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
