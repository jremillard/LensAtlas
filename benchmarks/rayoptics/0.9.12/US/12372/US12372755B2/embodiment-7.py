"""Miniature camera lens, 5 elements, 1.66 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0202, -0.069929, 2.057, -32.573, 222.34, -804.66, 1067.6, 0.0),
    3: (-99.8, -0.38921, -1.6483, -2.7927, 19.078, -88.366, 227.53, 0.0),
    4: (-99.8, -0.6153, -4.8916, 32.016, -217.58, 843.26, -1061.4, 0.0),
    5: (-36.249, 0.53147, -7.1678, 40.431, -137.85, 252.39, -196.61, 0.0),
    6: (2.1597, -0.38419, 3.1218, 188.55, 188.55, -533.42, 549.39, 0.0),
    7: (-39.329, -0.86067, 5.5064, -30.504, 25.331, 202.87, -668.6, 676.15),
    8: (99.8, -0.51032, 7.7365, -51.551, 196.99, -511.84, 772.5, -481.91),
    9: (-3.692, -0.51287, 2.1969, -6.0975, 23.092, -45.086, 39.103, -12.601),
    10: (-99.8, -0.64876, -1.2877, 6.0313, -8.0543, 5.2722, -1.7395, 0.23175),
    11: (-4.3716, -0.75154, 1.3745, -1.8754, 1.7454, -1.047, 0.35658, -0.050863),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.08, None),  # 1
    (1.024, 0.3, 1.54),
    (3.342, 0.12, None),
    (2.714, 0.18, 1.67),
    (1.536, 0.07, None),  # 5
    (4.233, 0.28, 1.54),
    (11.737, 0.09, None),
    (-10.029, 0.38, 1.54),
    (-0.465, 0.03, None),
    (1.668, 0.25, 1.54),  # 10
    (0.365, 0.39, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.14, None),  # 13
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
