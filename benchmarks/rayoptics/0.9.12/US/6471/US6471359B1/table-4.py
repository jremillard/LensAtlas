"""Wide projection lens for a flat television, 12.217 mm, field 79.7 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.61  # no value depends on it
DISTANCE = 550.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (1.573351, 6.74899e-06, -1.06946e-09),
    2: (-2.987658, 1.95198e-05, 4.28296e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (54.12247, 3.8, 1.492),  # 1
    (28.99368, 12.425458, None),
    (128.80707, 2.8, 1.7476),
    (30.1973, 15.338375, None),
    (93.37002, 2.6, 1.744),  # 5
    (34.96475, 13.233637, None),
    (-30.8413, 2.8, 1.572465),
    (-59.98418, 1.199447, None),
    (2514.57747, 5.073154, 1.582526),
    (-70.49557, 0.294997, None),  # 10
    (-2391.23133, 4.939323, 1.673148),
    (-71.08269, 64.0, None),
    (0.0, 11.975729, None),
    (-135.05089, 2.8, 1.716998),
    (20.27637, 9.751138, 1.755199),  # 15
    (-64.39001, 6.181027, None),
    (266.53142, 8.609736, 1.487489),
    (-21.03469, 2.2, 1.755198),
    (42.95067, 8.702788, 1.487489),
    (-67.5945, 0.1, None),  # 20
    (-1291.24473, 4.176773, 1.516798),
    (-113.15583, 0.1, None),
    (89.76361, 8.998417, 1.578168),
    (-47.79363, 15.0, None),
    (0.0, 1.0, 1.516798),  # 25
    (0.0, 1.5, None),
    (0.0, 31.3, 1.647689),
    (0.0, 25.9, 1.846662),
    (0.0, 0.7, 1.516798),
    (0.0, 2.5, None),  # 30
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
