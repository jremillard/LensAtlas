"""Projection television lens with better contrast, 49.6 mm, F/1.05, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 993.533  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.8632e-06, 1.2763e-09, 3.438e-12, -6.1097e-15, 4.2936e-18, -1.1331e-21),
    2: (-6.1972, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.1839e-06, -4.2905e-09, -1.9417e-11, 2.8597e-14, -6.6246e-18, -3.4765e-21),
    5: (0.0, -1.2812e-05, 5.5247e-09, 2.6914e-12, -4.3688e-14, 8.9033e-17, -5.3343e-20),
    8: (0.0, -1.9297e-05, 1.2974e-08, -6.1575e-11, 3.9989e-14, 1.6017e-16, -1.6699e-19),
    9: (0.0, -1.807e-05, -2.077e-08, 1.2949e-11, 1.8452e-14, 6.6601e-17, -1.0037e-19),
    11: (0.0, 9.8735e-07, 5.2566e-09, 9.4191e-11, -3.0032e-13, 5.0136e-16, -5.025e-19),
    12: (0.0, 4.1978e-06, 2.7997e-08, -9.033e-11, 5.7192e-13, -1.3969e-15, 9.4989e-19),
    13: (0.0, -1.4926e-05, 8.6673e-08, -4.6562e-10, 1.5639e-12, -2.7407e-15, 2.0333e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2676.2499, 8.0, 1.49354),  # 1
    (-52.7129, 12.04758, None),
    (0.0, 1.42639, None),
    (560.8589, 4.4, 1.59495),
    (34.1346, 0.88, None),  # 5
    (56.0863, 15.0, 1.64128),
    (-56.0863, 0.5, None),
    (32.7444, 8.0, 1.49354),
    (40.8753, 1.24197, None),
    (0.0, 2.0, None),  # 10
    (-900.0738, 6.0, 1.49354),
    (-55.287, 16.97013, None),
    (-24.3908, 3.0, 1.49354),
    (-27.0, 10.0, 1.432),
    (0.0, 2.0, 1.85513),  # 15
    (0.0, -0.00011, None),  # 16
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
