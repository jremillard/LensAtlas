"""Wide-angle lens, 2 elements, 0.87 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (16.005, 1.3252, -1.4936, -0.21568, -2.5552, -1.6221e-06, -1.4352e-06),
    2: (0.0575, 3.3222, 29.882, -207.62, 1258.5, 4.9403e-08, -4.1702e-10),
    4: (-90.0, -3.422, 29.371, -1175.5, 5191.7, -2.0131e-07, 4.3571e-08),
    5: (0.434, 0.52549, -7.1656, 105.51, -668.8, 2.5494e-08, -8.0269e-10),
    6: (0.0, -0.55175, -1.8052, -9.1508, 4.0814, -2.3728e-05, 8.3786e-09),
    7: (0.0, 0.53875, -3.3879, 3.8628, -2.2918, -8.0836e-06, 3.7892e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9021, 0.23, 1.54556),  # 1
    (0.6455, 0.37, None),
    (0.0, 0.014, None),
    (6.40245, 0.335, 1.545),
    (-0.4316, 0.308, None),  # 5
    (0.0, 0.306, 1.63),
    (0.0, 0.033, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5001, None),  # 9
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
