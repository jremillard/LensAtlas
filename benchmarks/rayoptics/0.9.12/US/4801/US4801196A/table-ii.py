"""Wide angle projection television lens, 59.3 mm F/1.13, table II. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.052e-08, -4.349e-11, -1.139e-14, 2.233e-18, 8.935e-22, -1.971e-25),
    2: (0.01, 4.766e-07, -1.859e-10, 1.535e-13, -2.795e-17, -6.048e-21, 4.819e-24),
    3: (-1.0, 3.95e-07, 6.432e-11, 1.77e-13, -5.371e-17, 5.561e-21, 1.286e-24),
    4: (0.0, 4.004e-07, 1.123e-10, -4.412e-14, -1.053e-16, 4.884e-21, 9.48e-24),
    5: (0.0, 2.393e-07, 1.915e-10, -2.083e-14, -9.563e-17, -7.131e-20, -3.804e-23),
    6: (0.0, 1.034e-06, 7.964e-10, 1.682e-13, -3.099e-16, -2.5e-19, 1.14e-22),
    7: (-0.1, -1.547e-05, 7.389e-09, -5.424e-12, -1.575e-15, -1.023e-17, 6.243e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (166.904, 6.243, 1.491),  # 1
    (75.237, 77.259, None),
    (46.372, 25.035, 1.491),
    (-595.864, 0.2, None),
    (96.866, 21.064, 1.491),  # 5
    (-210.113, 37.481, None),
    (-56.167, 2.0, 1.491),
    (0.0, 9.249457, None),  # 8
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
