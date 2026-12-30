"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.35  # no value depends on it
DISTANCE = 614.188  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.528519e-06, 3.448567e-12, -4.292583e-14, -3.619658e-17, -1.701987e-20, 1.314269e-23),
    2: (-1.0, 2.109818e-06, 3.023642e-09, 9.492966e-12, -1.157716e-15, -3.565703e-18, 4.268935e-21),
    3: (-1.0, -2.425213e-06, 5.080445e-09, 2.418222e-12, -6.174929e-15, -2.645332e-18, -5.539453e-21),
    4: (-1.0, 2.375087e-06, -2.036229e-08, 7.245023e-11, -9.508187e-14, -3.796912e-17, 1.020897e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (359.6287, 6.5, 1.491738),  # 1
    (22.9087, 33.97886, None),
    (-77.597, 6.5, 1.491738),
    (26.5091, 28.88589, None),
    (259.5916, 9.0, 1.833995),  # 5
    (-69.761, 1.0, None),
    (0.0, 82.7815, None),
    (0.0, 10.49429, None),
    (-126.309, 4.0, 1.48749),
    (-17.7188, 1.2, 1.833995),  # 10
    (-141.5408, 1.0, None),
    (327.7284, 3.5, 1.62229),
    (-30.9934, 10.14421, None),
    (55.8765, 1.2, 1.7725),
    (26.8653, 5.5, 1.48749),  # 15
    (-75.5073, 0.2, None),
    (31.6739, 4.5, 1.48749),
    (-209.7605, 4.24, None),
    (0.0, 25.0, 1.60738),
    (0.0, 4.24, None),  # 20
    (0.0, 3.0, 1.52249),
    (0.0, 0.0, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.00011, None),  # 24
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
