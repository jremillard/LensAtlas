"""Camera lens, 5 elements, 16.0040 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0002, 0.00014619, 6.643e-06, -7.1023e-08, 4.109e-09, -9.6544e-11),
    2: (-0.1099, 0.00025803, 6.6405e-06, -1.0307e-07, 6.7656e-09, -1.1955e-10),
    9: (-86.55, -0.00029169, 4.4067e-06, -2.7553e-06, 2.3171e-07, -9.0968e-09),
    10: (-14.1873, -0.00020187, -7.3405e-06, -1.5609e-07, 9.2933e-09, -3.5692e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.9072, 2.4962, 1.59),  # 1
    (-13.8437, 0.0365, None),
    (0.0, 4.8271, None),
    (25.8416, 2.9648, 1.61),
    (-13.7344, 0.1, None),  # 5
    (7.8967, 3.1069, 1.64),
    (-103.918, 1.7992, 1.76),
    (5.0453, 1.7333, None),
    (-54.5695, 5.0011, 1.72),
    (-27.4251, 2.7376, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 2.0, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.5509, None),  # 14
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
