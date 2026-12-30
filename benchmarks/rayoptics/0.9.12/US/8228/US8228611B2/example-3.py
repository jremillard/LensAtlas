"""Projection lens, 5 elements, 10.695 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.54  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00069618, 0.00024326, 5.7052e-06, 4.9465e-07, -5.9924e-08),
    2: (0.0, -0.0051393, 6.2863e-05, 1.4176e-05, 4.3113e-07, -1.6988e-08),
    3: (0.0, -0.0011108, 0.00013185, -1.1728e-06, 3.966e-07, -5.4129e-08),
    4: (0.0, 0.0045497, 0.00010414, 2.4897e-05, -2.7072e-06, 5.7832e-08),
    8: (0.0, 0.0026914, -0.00069995, 2.4785e-05, 3.086e-07, -1.1648e-08),
    9: (0.0, -0.0032639, -0.00022009, -7.3391e-05, 1.116e-05, -8.3395e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.47584, 0.7, 1.53116),  # 1
    (11.48618, 0.21994, None),
    (172.902, 1.763714, 1.53116),
    (-4.02188, 0.1, None),
    (0.0, 0.1, None),  # 5
    (4.909292, 2.324839, 1.772739),
    (171.7792, 0.1, None),
    (12.27271, 0.7, 1.631919),
    (3.090737, 8.207207, None),
    (7.527813, 2.814779, 1.53116),  # 10
    (-83.3237, 0.69248, None),
    (0.0, 0.4, 1.508469),
    (0.0, 0.306, None),  # 13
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
