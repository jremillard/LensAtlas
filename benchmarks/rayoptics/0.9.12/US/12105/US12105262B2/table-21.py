"""Camera lens, 5 elements, 16.7472 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.009, -0.0005965, -8.283e-06, -1.062e-07, -4.229e-09, -1.604e-11),
    2: (0.326, -0.0006704, -1.192e-05, -9.022e-08, -1.699e-08, 3.355e-10),
    9: (34.0, -0.0005136, -1.8e-05, 1.145e-06, -8.131e-08, 2.155e-09),
    10: (71.0, -0.000599, -1.025e-05, 5.818e-07, -2.772e-08, 4.048e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5151, 2.0, 1.59),  # 1
    (6.6702, 1.4674, None),
    (0.0, 6.814, None),
    (37.1953, 3.39, 1.62),
    (-14.2103, 0.1, None),  # 5
    (9.53, 3.27, 1.62),
    (-60.0, 3.611, 1.73),
    (7.311, 2.4898, None),
    (55.34, 4.412, 1.69),
    (39.0493, 0.9335, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.9287, None),  # 12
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
