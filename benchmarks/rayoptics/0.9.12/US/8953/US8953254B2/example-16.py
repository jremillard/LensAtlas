"""Miniature camera lens, 6 elements, 1.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.1989, 0.0, -0.48891, 0.0, -0.89354, 0.0, -2.3704, 0.0, -1357.1, 0.0, -2673.9, 0.0, 236800.0, 0.0, -2155400.0),
    2: (10.0, 0.0, -3.0443, 0.0, 77.679, 0.0, -1264.3, 0.0, 2531.2, 0.0, 53040.0, 0.0, -374420.0, 0.0, 618180.0),
    3: (10.0, 0.0017845, -1.2083, -30.281, 473.86, -2073.3, 4658.4, -9969.2, 14430.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.78272, 0.2881, -5.1726, 33.554, 1.1631, -110.25, -110.59, -1064.9, 5884.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.58626, 2.33, -33.559, 82.954, 15.23, -260.97, -496.3, 1240.7, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (10.558, -0.1374, -5.189, 19.447, -27.84, -122.23, 217.58, 1124.2, -2664.6, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.4187, 0.62694, -15.822, 133.35, 76.866, -2539.3, 7679.6, -7879.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, -0.55657, -9.5293, 36.562, -30.536, -15.448, 55.728, -17.56, -35.319, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (11.792, 0.71255, 3.8597, -19.766, -2.4214, 121.26, -190.93, -187.9, 113.28, 1373.4, -1432.7, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -0.9264, 11.039, -13.808, -29.845, 29.167, 46.853, 20.347, -36.41, -191.3, 167.59, 0.0, 0.0, 0.0, 0.0),
    11: (-12.0, 0.0, -4.0918, 0.0, 14.984, 0.0, -16.548, 0.0, -8.2909, 0.0, 15.864, 0.0, 0.94964, 0.0, 0.0),
    12: (-4.4255, -0.60602, -3.0148, 9.1746, -9.5584, 0.9514, -4.7642, 16.305, -2.9103, -12.168, 5.3354, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.478, 0.223, 1.535),  # 1
    (33.487, 0.02, None),
    (-8.262, 0.079, 1.636),
    (1.255, 0.106, None),
    (1.329, 0.121, 1.535),  # 5
    (2.063, 0.077, None),
    (-1.207, 0.099, 1.636),
    (-1.641, 0.074, None),
    (2.719, 0.131, 1.535),
    (5.459, 0.045, None),  # 10
    (0.415, 0.186, 1.535),
    (0.307, 0.124, None),
    (0.0, 0.027, 1.518),
    (0.0, 0.151, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
