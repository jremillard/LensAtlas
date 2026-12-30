"""Zoom projector lens 15.3 to 18.1 mm F/2, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.77  # no value depends on it

POSITIONS = {  # d10, d17, d20, d24, d28
    1: (12.24, 1.0, 1.0, 1.54, 2.02),
    2: (4.58, 2.79, 7.56, 1.3, 1.54),
    3: (0.99, 3.77, 11.2, 0.66, 1.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0289758, -1.24937e-07, 3.2469e-09, -2.37336e-11, 5.25583e-14),
}  # fmt: skip


def rows(d10, d17, d20, d24, d28):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (115.356, 3.593, 1.72),  # 1
        (-1411.068, 0.065, None),
        (50.378, 1.582, 1.6968),
        (23.001, 6.117, None),
        (1208.83, 1.79, 1.6968),  # 5
        (35.77, 6.198, None),
        (-36.326, 1.626, 1.6968),
        (92.829, 7.506, None),
        (-106.651, 4.537, 1.834),
        (-35.136, d10, None),  # 10
        (43.718, 5.028, 1.6398),
        (-895.592, 22.986, None),
        (23.758, 1.702, 1.6516),
        (15.326, 19.386, None),
        (0.0, 4.52962, None),  # 15
        (73.46, 4.509, 1.51633),
        (-26.599, d17, None),
        (-51.513, 1.616, 1.834),
        (29.012, 5.719, 1.51823),
        (-29.072, d20, None),  # 20
        (-29.187, 1.605, 1.834),
        (51.207, 0.15, None),
        (42.108, 5.421, 1.80518),
        (-42.704, d24, None),
        (-68.804, 1.605, 1.80518),  # 25
        (24.157, 11.464, 1.60311),
        (-24.499, 1.702, 1.80518),
        (-41.387, d28, None),
        (73.388, 5.224, 1.84666),
        (-72.276, 1.0, None),  # 30
        (0.0, 60.0, 1.744),
        (0.0, 6.0, 1.51633),
        (0.0, 10.14085, None),  # 33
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
