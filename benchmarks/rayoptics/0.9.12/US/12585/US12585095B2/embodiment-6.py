"""Small fast projection lens f/1.05, 4.6 mm, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.1539, -0.001839, 0.00048, -0.0001134, -4.558e-06, 2.602e-06, 4.437e-08),
    2: (0.9999, 0.005828, -0.0003273, 3.526e-05, 2.648e-05, -1.142e-06, -2.602e-07),
    3: (-0.4537, 0.007969, 0.01253, 0.0003411, 2.982e-05, -5.299e-05, 0.0),
    4: (-2.834, -0.0506, 0.0197, -0.0004553, -0.0004578, 7.688e-05, 0.0),
    5: (0.6752, -0.01546, 0.00454, -0.0008779, 1.852e-05, 1.397e-05, -1.483e-06),
    6: (1.0, -0.02515, 0.004703, -0.0003567, 1.974e-06, -2.498e-06, 2.021e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.74, 1.716, 1.545),  # 1
    (15.67, 1.426, None),
    (-1.603, 0.557, 1.651),
    (-1.722, 0.103, None),
    (3.73, 1.762, 1.545),  # 5
    (5.753, 0.514, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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
out["image"] = focus(lens)
print(json.dumps(out))
