"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (8.987, -0.027536, 0.0426, -0.028061, 0.013592),
    5: (-83.8153, 0.039328, -0.039784, 0.0071802, 0.0),
    6: (7.4795, 0.12216, -0.062283, 0.010173, 0.0),
    7: (-2.4784, 0.031637, -0.010931, 0.0027926, 0.00051589),
    8: (-2.1822, -0.035837, -0.0015145, 0.0014274, -0.00010646),
    9: (-3.394, -0.029231, 0.0026368, -0.00030961, 3.1131e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.9186, 0.8621, 1.60311),
    (-12.7072, 0.3557, None),
    (-4.2153, 0.6, 1.57268),
    (5.7138, 0.2967, None),  # 5
    (-6.1337, 0.8514, 1.50913),
    (-2.1486, 0.2, None),
    (1.99, 0.9374, 1.50913),
    (1.7071, 1.5351, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.3453, None),  # 11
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
