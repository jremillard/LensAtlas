"""Infrared dot projector lens f/2.56, 3.12 mm, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 600.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.10563, 0.01525, 0.0086299, 0.039978, 0.096474, 0.082394),
    7: (1.0342, 0.010738, 0.061301, 0.2267, 0.52872, 0.11756),
    8: (-0.13046, -0.035822, -0.001906, 0.10143, 0.25714, 0.0),
    9: (-0.74496, 0.3017, -0.38235, 1.7018, -32.807, 0.0),
    10: (0.25859, 0.3047, 4.96, -26.959, -94.032, 0.0),
    11: (-0.75435, 1.6966, 3.8749, 12.713, -71.634, 0.0),
    12: (-2.0595, 1.043, -0.59033, 9.4912, -33.674, 31.745),
    13: (0.048649, 0.065163, -0.049635, 0.55285, -0.77856, 1.3971),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.015, None),  # 1
    (0.0, 0.26, 1.451),
    (0.0, 0.05, None),
    (0.0, 0.352, 1.508),
    (0.0, 0.08, None),  # 5
    (1.089, 0.443, 1.641),
    (1.798, 0.05, None),
    (0.861, 0.629, 1.536),
    (0.816, 0.445, None),
    (-0.639, 0.3, 1.618),  # 10
    (-0.838, 0.153, None),
    (-1.119, 0.76, 1.618),
    (-0.871, 0.201, None),  # 13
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
