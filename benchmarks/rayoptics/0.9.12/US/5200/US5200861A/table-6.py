"""Wide-angle projection lens with even light, 49.1 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1030.987  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.2278e-05, 5.9689e-08, -6.0642e-10, 4.5981e-12, -1.5098e-14, 2.2978e-17),
    2: (0.0, 7.2983e-06, 1.5581e-07, -1.5411e-09, 6.2181e-12, 2.6556e-14, -1.1399e-16),
    4: (0.0, -7.2983e-06, -1.5581e-07, 1.5411e-09, -6.2181e-12, -2.6556e-14, 1.1399e-16),
    5: (0.0, -1.2278e-05, -5.9689e-08, 6.0642e-10, -4.5981e-12, 1.5098e-14, -2.2978e-17),
    13: (0.0, -1.8416e-06, 1.8305e-10, -8.9895e-14, 1.1557e-17, 7.6324e-21, -1.3759e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.7376, 5.5, 1.49378),  # 1
    (16.4354, 14.46, None),
    (0.0, 8.676, None),
    (-16.4354, 5.5, 1.49378),
    (-23.7376, 0.7, None),  # 5
    (149.1692, 9.8, 1.8108),
    (-58.3276, 10.2857, None),
    (-94.3722, 2.8, 1.81264),
    (47.5779, 27.9659, 1.51872),
    (-68.9731, 0.28, None),  # 10
    (103.6153, 15.0, 1.64128),
    (-1178.895, 0.28, None),
    (67.1063, 16.0, 1.49378),
    (0.0, 44.2202, None),
    (0.0, 7.5, 1.52458),  # 15
    (0.0, 0.0007, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
