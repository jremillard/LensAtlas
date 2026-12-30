"""Cinema projection lens, 75 mm, with focal length extender. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 8.9e-08, -1.7e-10, -7e-14),
    13: (0.0, 6.1e-08, -2e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (260.116, 6.0, 1.6477),  # 1
    (83.104, 13.18, None),
    (279.392, 6.0, 1.497),
    (59.207, 26.8, None),
    (-41.633, 10.0, 1.5168),  # 5
    (-45.62, 0.1, None),
    (206.589, 9.3, 1.5584),
    (-120.219, 3.5, None),
    (44.003, 9.45, 1.5688),
    (47.538, 33.32, None),  # 10
    (49.083, 5.71, 1.497),
    (30.177, 7.12, None),
    (-447.776, 1.9, 1.62),
    (62.709, 1.08, None),
    (50.447, 9.9, 1.603),  # 15
    (-135.991, 10.61, None),
    (62.451, 4.97, 1.8467),
    (108.556, 3.24, 1.883),
    (86.779, 5.63, None),
    (-163.039, 2.41, 1.883),  # 20
    (180.333, 23.02, None),
    (-450.881, 15.57, 1.5924),
    (-35.655, 21.6, 1.6134),
    (-62.146, 11.39, None),
    (-995.653, 4.94, 1.6134),  # 25
    (56.656, 5.0, None),
    (65.581, 11.7, 1.4388),
    (-165.829, 0.12, None),
    (84.755, 7.7, 1.4388),
    (-750.449, 12.0, None),  # 30
    (0.0, 116.5, 1.5168),
    (0.0, 3.0, 1.5085),
    (0.0, 4.0866, None),  # 33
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
