"""Wide-angle lens, 7 elements, 4.001 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (44.91, 0.001791, -7.379e-05, 4.909e-06, -3.296e-07, 1.82e-08, -7.311e-10, 1.845e-11, -2.516e-13, 1.332e-15),
    4: (-1.898, 0.01005, -0.001423, 0.0006767, -0.0002182, 5.587e-05, -9.208e-06, 8.752e-07, -4.383e-08, 8.961e-10),
    5: (0.4571, 0.003399, -0.001253, 0.0003695, -8.297e-05, 2.019e-05, -3.838e-06, 4.123e-07, -2.141e-08, 4.167e-10),
    6: (95.0, -0.008704, -0.0009645, 0.005093, -0.005165, 0.003099, -0.00113, 0.0002437, -2.816e-05, 1.332e-06),
    7: (-5.588, -0.01064, -0.0001501, 0.00149, -0.001322, 0.0005836, -0.0001298, 1.087e-05, 0.0, 0.0),
    8: (-14.19, -0.02977, 0.01042, -0.004013, 0.001037, -0.0001647, 1.339e-05, -5.101e-07, 0.0, 0.0),
    9: (24.3, -0.02737, 0.008129, -0.003222, 0.001073, -0.000291, 5.849e-05, -8.188e-06, 6.958e-07, -2.794e-08),
    10: (-6.191, -0.004575, 0.001773, -0.0004418, 7.254e-05, -9.332e-06, 9.127e-07, -6.543e-08, 3.285e-09, -9.075e-11),
    11: (-90.0, -0.007911, 0.003395, -0.001163, 0.0003424, -6.861e-05, 8.962e-06, -7.323e-07, 3.37e-08, -6.595e-10),
    12: (-5.607, -0.01307, 0.003417, -0.0007412, 0.0001341, -1.629e-05, 1.405e-06, -8.354e-08, 2.805e-09, -3.481e-11),
    13: (-13.12, -0.0214, 0.0004411, 0.0003349, -6.303e-05, 6.13e-06, -3.562e-07, 1.229e-08, -2.319e-10, 1.836e-12),
    14: (-4.099, -0.0176, 0.002273, -0.0002166, 1.467e-05, -7.017e-07, 2.27e-08, -4.656e-10, 5.475e-12, -2.911e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.699, 1.386, 1.6385),  # 1
    (6.239, 4.507, None),
    (-40.0, 4.768, 1.661),
    (8.127, 0.2, None),
    (4.013, 3.45, 1.6153),  # 5
    (-420.689, 0.449, None),
    (7.195, 1.728, 1.6192),
    (-4.543, 0.115, None),
    (14.177, 0.62, 1.661),
    (3.636, 0.747, None),  # 10
    (181.856, 1.056, 1.5346),
    (-9.665, 1.599, None),
    (4.691, 0.884, 1.6153),
    (2.731, 0.407, None),
    (0.0, 0.3, 1.5233),  # 15
    (0.0, 0.959, None),  # 16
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
