"""Miniature camera lens, 6 elements, 2.97 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.4551, 0.37726, -0.868073, 0.927643, -0.211991, -1.18004, 1.92217),
    2: (0.0, -0.363454, 1.08829, -2.68557, 2.27172, -2.3409, 23.5176),
    4: (0.0, -0.350275, 1.54881, -1.918, -0.986526, 4.31588, -15.1135),
    5: (-3.05562, -0.00840076, -0.0109377, 0.0241985, 0.269982, -0.371826, 0.0),
    6: (2.18637, 0.00572407, 0.00804536, -0.0160284, -0.176529, 0.205019, 0.0),
    7: (14.8693, -0.235008, 0.497493, 0.112714, -2.05486, 3.24235, -1.53416),
    8: (0.0, -0.583783, 0.247327, -1.52682, 3.4585, -1.96437, 0.0),
    9: (0.0, -0.427941, 0.46461, -0.945441, 1.1978, -0.608548, 0.0),
    10: (-88.8118, -0.415507, 0.933213, -1.28187, 1.21224, -0.567406, 0.067663),
    11: (-2.9878, -0.34875, 0.392467, -0.443618, 0.518385, -0.187327, 0.0),
    12: (0.0, -0.133841, 0.088775, 0.015181, -0.0613613, 0.0285923, -0.00381936),
    13: (-7.2812, -0.179577, 0.128566, -0.0695145, 0.0226651, -0.00428691, 0.000340896),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.616811, 0.359, 1.544),  # 1
    (15.103118, 0.044, None),
    (0.0, 0.038, None),
    (6.674665, 0.26, 1.634),
    (4.711021, 0.066, None),  # 5
    (5.045327, 0.3, 1.634),
    (4.560225, 0.212, None),
    (12.744354, 0.26, 1.634),
    (3.299779, 0.125, None),
    (-5.083431, 0.658, 1.544),  # 10
    (-0.652865, 0.121, None),
    (-10.653382, 0.363, 1.544),
    (0.856067, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.482, None),  # 15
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
