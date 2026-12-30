"""Wide zoom projector lens 20.49 to 34.84 mm, F/2.07 to F/2.7, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d10, d20
    1: (21.9, 38.7),
    2: (11.13, 46.1),
    3: (2.1, 56.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (376.158, 6.73786e-05, -1.52616e-07, 5.16285e-10, -5.35296e-13),
    4: (51.0936, 5.8401e-05, -1.96316e-07, 6.75631e-10, -1.27628e-12),
    11: (0.225323, -6.36685e-06, -3.36434e-09, 1.37668e-11, -3.38975e-14),
    12: (-3.64182, 9.74482e-06, -2.81257e-09, 0.0, 0.0),
    20: (-17.1317, -3.63413e-05, 1.84683e-07, -5.78782e-10, 9.36511e-13),
}  # fmt: skip


def rows(d10, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (41.806, 1.7, 1.8042),  # 1
        (19.421, 4.6, None),
        (339.559, 3.22, 1.50914),
        (146.858, 11.82, None),
        (-37.83, 1.59, 1.497),  # 5
        (176.091, 0.53, None),
        (55.888, 6.0, 1.80518),
        (-638.362, 6.1, None),
        (-22.304, 1.2, 1.6968),
        (-30.294, d10, None),  # 10
        (26.674, 6.7, 1.6691),
        (-58.835, 0.88, None),
        (52.722, 2.4, 1.6968),
        (64.463, 1.15, 1.7552),
        (27.18, 8.11, None),  # 15
        (-34.072, 1.07, 1.8061),
        (76.559, 5.92, 1.48749),
        (-25.425, 0.1, None),
        (138.095, 4.56, 1.5176),
        (-36.649, d20, None),  # 20
        (0.0, 3.0, 1.5168),
        (0.0, 0.42, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
