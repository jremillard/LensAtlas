"""Zoom lens, 17 elements, 29.22 to 350.06 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d13, d22, d25, d27, d30
    1: (2.64, 117.77, 40.76, 4.1, 39.35, 8.85, 22.41013),
    2: (98.22, 22.2, 11.52, 27.29, 52.78, 1.46, 22.461681),
    3: (115.75, 4.67, 5.51, 35.34, 45.61, 6.59, 22.463263),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.513265, 8.70559e-07, 2.82689e-10, 5.01107e-13),
    14: (-0.685397, -2.98975e-09, -1.62801e-10, 3.65985e-14),
    18: (0.755655, -2.59343e-06, -3.341e-10, -5.60596e-13),
    23: (134.806, 4.9662e-07, -3.04205e-10, 3.60323e-13),
    27: (6.80445, -3.77298e-07, -2.6916e-10, 8.55024e-14),
}  # fmt: skip


def rows(d5, d12, d13, d22, d25, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (305.835, 4.38, 1.9165),  # 1
        (136.484, 21.6, 1.59522),
        (-5171.068, 0.46, None),
        (134.374, 15.89, 1.59522),
        (1128.496, d5, None),  # 5
        (145.464, 2.92, 1.85135),
        (46.127, 14.44, None),
        (-88.153, 2.19, 1.59522),
        (58.535, 7.87, 1.95906),
        (173.425, 7.76, None),  # 10
        (-54.885, 2.04, 1.6968),
        (-111.212, d12, None),
        (0.0, d13, None),
        (54.374, 13.7, 1.59349),
        (-272.852, 14.78, None),  # 15
        (271.591, 2.92, 1.738),
        (48.383, 3.21, None),
        (48.139, 11.1, 1.59349),
        (-221.253, 2.1, None),
        (98.862, 10.46, 1.497),  # 20
        (-49.268, 2.75, 1.65412),
        (-106.474, d22, None),
        (-818.992, 6.42, 1.95906),
        (-87.882, 2.04, 1.883),
        (37.127, d25, None),  # 25
        (131.936, 8.84, 1.59522),
        (-257.265, d27, None),
        (111.434, 10.75, 1.59522),
        (-103.993, 2.17, 1.85478),
        (-177.79, d30, None),  # 30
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
