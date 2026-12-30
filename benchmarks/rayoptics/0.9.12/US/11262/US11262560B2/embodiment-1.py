"""Infrared lens with four plastic lenses, 4 elements, 2.08 mm, f/1.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.86085, -0.053424, -0.066551, 0.13578, -0.35371, 0.36368, -0.41074, 0.20511),
    4: (-0.16378, -0.16335, -0.29936, 0.44389, -0.68111, 0.43426, 0.0075065, -0.049923),
    5: (-1.3669, -0.15405, -0.076767, 0.15459, -0.82803, 1.2584, -0.64547, 0.10571),
    6: (-0.48018, -0.10303, 0.074024, -1.0396, 1.9043, -1.8461, 0.93627, -0.15556),
    7: (-374.0, -0.093088, 0.99932, -6.0355, 15.119, -20.61, 14.883, -4.333),
    8: (-0.49534, 0.50214, -1.4519, 2.4229, -2.0153, 1.5947, -1.8563, 1.1934),
    9: (-4.6934, -0.33121, -0.17092, 0.48202, 0.084188, -0.79893, 0.48131, -0.045439),
    10: (-4.7426, -0.09589, -0.34349, 0.76472, -0.80947, 0.43366, -0.10999, 0.0083176),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.155, None),  # 1
    (0.0, -0.155, None),
    (1.412, 0.418, 1.6222),
    (1.645, 0.173, None),
    (1.494, 0.452, 1.6222),  # 5
    (2.605, 0.308, None),
    (-4.842, 0.333, 1.6222),
    (-1.186, 0.032, None),
    (1.075, 0.267, 1.6222),
    (0.722, 0.532, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.3, None),  # 12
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
