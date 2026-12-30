"""Infrared lens, 4 elements, 1.241 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.513, 0.34675, -0.167, 1.002, -4.7244, 7.1116, -3.3428),
    3: (-11.551, 0.73313, 0.13668, -4.1742, 23.873, -76.178, 88.096),
    5: (19.994, 0.35677, -5.443, 46.055, -322.78, 1093.0, -1552.6),
    6: (-1.794, -0.12603, -0.53692, -9.2919, 67.894, -186.45, 182.68),
    7: (-0.56473, 2.4348, -14.208, 74.22, -171.54, 180.39, -38.878),
    8: (-2.0111, -0.46574, -0.91468, 9.2925, -16.59, 9.3225, 1.14),
    9: (-6.5629, 0.37808, -3.9923, 21.204, -66.285, 105.42, -72.418),
    10: (-4.9315, -0.40044, -0.13309, 3.8091, -13.698, 16.729, -7.1563),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, None),  # 1
    (-1.191, 0.283, 1.5264),
    (-1.351, 0.324, None),
    (0.0, -0.029, None),
    (2.447, 0.59, 1.5264),  # 5
    (-1.275, 0.245, None),
    (-0.466, 0.314, 1.6149),
    (-0.574, 0.03, None),
    (0.716, 0.402, 1.5264),
    (0.814, 0.523, None),  # 10
    (0.0, 0.3, 1.51),
    (0.0, 0.045, None),  # 12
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
