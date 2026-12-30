"""Zoom lens, 25 elements, 7.57 to 147.7 mm, f/2.26 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.38  # no value depends on it

POSITIONS = {  # d18, d24, d26, d29, d50
    1: (1.63, 3.85, 66.2, 9.58, 10.855393),
    2: (47.25, 3.6, 15.25, 15.15, 10.870849),
    3: (68.69, 3.3, 7.36, 1.91, 10.924517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.004936, 1.995547e-06, 2.351656e-11, -3.941929e-12, -8.686622e-15),
    25: (-0.001497, -2.09972e-06, 8.988572e-10, 5.141351e-13, -4.965587e-16),
}  # fmt: skip


def rows(d18, d24, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-9891.035, 2.1, 1.7725),  # 1
        (82.616, 18.87, None),
        (-247.087, 1.9, 1.7725),
        (308.047, 1.0, None),
        (130.732, 7.37, 1.84665),  # 5
        (859.752, 1.48, None),
        (342.859, 7.16, 1.43387),
        (-267.871, 18.49, None),
        (316.763, 2.0, 1.84665),
        (94.02, 0.43, None),  # 10
        (98.616, 13.84, 1.5924),
        (-213.08, 0.2, None),
        (150.721, 7.81, 1.43387),
        (-771.668, 0.2, None),
        (113.01, 8.4, 1.43387),  # 15
        (1458.43, 0.2, None),
        (79.258, 6.71, 1.5924),
        (186.623, d18, None),
        (42.373, 1.2, 1.816),
        (17.792, 3.44, None),  # 20
        (60.645, 1.94, 1.816),
        (45.848, 3.16, None),
        (-40.72, 1.2, 1.816),
        (26.205, d24, None),
        (33.557, 3.57, 1.84665),  # 25
        (-530.246, d26, None),
        (-28.631, 1.0, 1.7725),
        (49.413, 2.57, 1.80517),
        (-147.138, d29, None),
        (0.0, 2.16, None),  # 30
        (119.23, 4.55, 1.53171),
        (-40.653, 0.2, None),
        (57.643, 3.56, 1.5168),
        (-209.636, 0.3, None),
        (42.879, 6.04, 1.497),  # 35
        (-42.879, 1.7, 1.79951),
        (52.199, 1.0, None),
        (120.122, 4.07, 1.51454),
        (-47.75, 0.3, None),
        (24.086, 7.23, 1.48749),  # 40
        (-47.92, 1.5, 1.8348),
        (18.418, 3.32, None),
        (29.609, 7.61, 1.5168),
        (-21.472, 1.5, 1.816),
        (285.86, 0.15, None),  # 45
        (49.545, 7.41, 1.51741),
        (-23.902, 0.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d50, None),  # 50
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
