"""Wide-angle lens, 5 elements, 2.99 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    2: (-0.82259, 0.024001, 1.9428, -19.209, 132.15, -653.52, 2220.9, -4806.2, 5800.3, -2955.8, 0.0),
    3: (-92.051, 0.36441, -4.8711, 43.347, -290.08, 1230.2, -3188.9, 4817.1, -3848.3, 1307.0, 0.0),
    4: (100.0, -0.0491, 1.7989, -22.802, 205.6, -1192.6, 4529.5, -10725.0, 14258.0, -8000.2, 0.0),
    5: (35.057, 0.05992, 4.8735, -62.046, 506.16, -2388.4, 6384.6, -8359.0, 2235.3, 3617.4, 0.0),
    6: (35.491, -0.17062, -2.2949, 29.482, -200.17, 689.56, -553.67, -3756.4, 11731.0, -10564.0, 147.99),
    7: (7.5355, -0.24083, 0.043558, -0.64155, 6.1821, -22.568, 46.094, -49.587, 23.212, -2.743, 0.0),
    8: (1.0554, -0.14321, 0.002486, 0.04699, 0.24199, -0.32272, 0.15835, -0.03709, 0.005126, -0.00056, 0.0),
    9: (-2.6826, -0.04381, -0.20478, 0.51713, -0.4233, 0.20829, -0.11181, 0.057916, -0.01701, 0.00195, 0.0),
    10: (-10.792, -0.20516, 0.19696, -0.06489, -0.01191, 0.019052, -0.00771, 0.001621, -0.00018, 8.41e-06, 0.0),
    11: (-27.644, -0.07971, -0.00272, 0.051052, -0.05352, 0.028983, -0.00926, 0.001743, -0.00018, 7.54e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.199, None),  # 1
    (0.948, 0.37, 1.545),
    (2.997, 0.039, None),
    (128.96, 0.194, 1.671),
    (7.772, 0.264, None),  # 5
    (-3.622, 0.201, 1.661),
    (-4.662, 0.299, None),
    (-2.811, 0.612, 1.545),
    (-0.834, 0.29, None),
    (-1.437, 0.282, 1.545),  # 10
    (2.1, 0.421, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.3, None),  # 13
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
