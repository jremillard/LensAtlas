"""Wide zoom projector lens 20.46 to 34.78 mm, F/2.07 to F/2.8, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d9, d19
    1: (17.87, 38.0),
    2: (8.52, 47.48),
    3: (2.16, 58.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-63284.3, 0.000114298, -3.93675e-07, 1.23347e-09, -1.82823e-12),
    4: (38.9146, 0.000108471, -4.47785e-07, 1.29272e-09, -2.60624e-12),
    10: (0.405991, -8.52607e-06, -1.63933e-08, 2.40787e-11, -1.38186e-13),
    11: (-3.65067, 8.01662e-06, -1.19792e-08, 0.0, 0.0),
    17: (-0.695081, 6.61517e-06, 2.89296e-08, -4.92831e-11, -1.7423e-13),
    19: (-16.1748, -3.44867e-05, 1.99889e-07, -6.39136e-10, 1.24645e-12),
}  # fmt: skip


def rows(d9, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.293, 2.0, 1.8061),  # 1
        (19.757, 5.0, None),
        (360.804, 4.43, 1.50914),
        (74.067, 15.05, None),
        (-23.402, 1.5, 1.497),  # 5
        (32.513, 4.19, 1.80518),
        (-141.071, 4.95, None),
        (-17.318, 2.5, 1.80518),
        (-22.631, d9, None),
        (28.534, 6.08, 1.6691),  # 10
        (-68.651, 4.0, None),
        (51.012, 2.8, 1.6968),
        (145.297, 1.89, 1.80518),
        (35.542, 4.0, None),
        (-46.619, 1.0, 1.8061),  # 15
        (42.19, 6.0, 1.48749),
        (-31.395, 0.1, None),
        (149.021, 4.3, 1.5176),
        (-35.92, d19, None),
        (-100.0, 3.5, 1.834),  # 20
        (-42.443, 0.7, None),
        (0.0, 3.0, 1.5168),
        (0.0, 0.442, None),  # 23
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
