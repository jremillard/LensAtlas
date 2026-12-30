"""Camera lens, 7 elements, 2.2476 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-7.2, -0.0082445, 0.00085747, -9.6265e-05, 7.2569e-06, -1.7582e-06),
    6: (182.2, -0.00039478, 1.9495e-05, 6.4909e-06, -5.2342e-07, 3.4039e-08),
    7: (-0.65, 0.00014043, 0.00012451, 8.1853e-06, -9.1393e-07, 1.1089e-07),
    8: (-200.0, 0.0013994, 0.00047349, -1.9176e-05, 8.6092e-07, 1.0239e-06),
    13: (-8.0877, -0.0021965, 8.4767e-05, 2.6707e-05, -4.0491e-06, 2.0031e-07),
    14: (0.0193, 0.00074617, -9.883e-05, 3.5837e-05, -4.5496e-06, 2.8535e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.08, 1.1, 1.77),  # 1
    (5.808, 3.4645, None),
    (21.29, 0.92, 1.69),
    (3.484, 3.481, None),
    (-4.3273, 2.39, 1.59),  # 5
    (-70.41, 0.25, None),
    (4.1, 3.232, 1.74),
    (-21.6971, 0.0181, None),
    (0.0, 0.3509, None),
    (4.373, 3.41, 1.5),  # 10
    (-2.7057, 0.71, 1.77),
    (8.84, 0.4208, None),
    (7.483, 2.55, 1.56),
    (-4.6658, 0.1481, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 2.8222, None),  # 16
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
