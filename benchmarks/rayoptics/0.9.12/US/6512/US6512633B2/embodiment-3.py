"""Camera lens, 15 elements, 235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    21: (0.0, 8.92e-07, -9.5405e-10),
    22: (0.0, 1.258e-06, -7.9657e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.733, 12.746, 1.4952),  # 1
    (-269.652, 0.335, None),
    (88.135, 11.551, 1.4952),
    (-1107.432, 2.007, None),
    (-349.051, 2.947, 1.6942),  # 5
    (111.117, 62.136, None),
    (-144.374, 1.992, 1.65446),
    (-270.676, 1.075, None),
    (74.63, 3.186, 1.60331),
    (267.072, 2.39, None),  # 10
    (-398.1, 5.178, 1.71736),
    (-43.343, 1.474, 1.60311),
    (119.473, 2.509, None),
    (-102.517, 1.354, 1.67),
    (57.623, 16.33, None),  # 15
    (0.0, 1.0, None),
    (151.451, 2.5, 1.6968),
    (-125.307, 2.0, None),
    (42.511, 9.0, 1.5817),
    (-52.83, 1.2, 1.80741),  # 20
    (-179.694, 1.144, None),
    (96.194, 2.0, 1.7725),
    (30.278, 4.441, None),
    (44.957, 2.0, 1.6968),
    (40.714, 0.1, None),  # 25
    (40.714, 4.5, 1.71736),
    (49.778, 3.0, None),
    (-47.43, 2.0, 1.7106),
    (-41.828, 7.392, None),
    (0.0, 1.434, 1.5168),  # 30
    (0.0, 53.576561, None),  # 31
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
