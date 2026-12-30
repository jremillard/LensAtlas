"""Infrared lens, 4 elements, 1.137 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.2894, 0.4554, -0.24186, 1.0748, -4.5161, 6.9923, -3.6134),
    3: (-8.3994, 0.63321, 0.80617, -3.0908, 21.199, -81.978, 115.71),
    5: (19.519, 0.40053, -6.2522, 46.866, -318.16, 1079.1, -1552.6),
    6: (-0.26858, -0.22477, -0.40891, -9.4895, 67.333, -186.72, 175.04),
    7: (-0.557, 2.4706, -14.495, 73.612, -171.95, 180.86, -40.306),
    8: (-2.3678, -0.50278, -1.0381, 9.1363, -16.956, 8.6218, 0.72118),
    9: (-4.0, 0.72251, -4.0427, 21.215, -66.139, 104.6, -72.057),
    10: (-3.8422, 0.065888, 0.41413, 3.214, -14.959, 17.413, -7.0507),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, None),  # 1
    (-0.761, 0.311, 1.5264),
    (-0.947, 0.308, None),
    (0.0, -0.013, None),
    (2.438, 0.488, 1.5264),  # 5
    (-1.255, 0.286, None),
    (-0.467, 0.267, 1.6149),
    (-0.565, 0.03, None),
    (0.61, 0.296, 1.5264),
    (0.734, 0.569, None),  # 10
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
