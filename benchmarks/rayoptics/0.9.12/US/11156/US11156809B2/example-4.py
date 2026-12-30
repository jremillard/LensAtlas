"""Lens for one eye of a stereo endoscope, 10 elements, 1.997 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (38.0, 0.43, 1.29),
    2: (60.0, 0.81, 0.91),
    3: (96.0, 1.19, 0.53),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00338719, 0.00154687),
    6: (0.0, 0.00220409, 0.0),
    10: (0.0, -0.00232878, 0.000118533),
    18: (0.0, 0.00519576, 0.000522167),
    20: (0.0, 0.00505269, -0.000280411),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.48, 1.76823),  # 1
        (0.0, 0.29, None),
        (8.871, 0.48, 1.8061),
        (3.942, 0.68, None),
        (-3.489, 0.34, 1.7645),  # 5
        (4.269, 0.3, None),
        (21.441, 1.08, 1.883),
        (-2.754, 0.27, 1.52249),
        (-19.593, 0.29, None),
        (7.802, 0.77, 1.883),  # 10
        (-10.862, 0.21, None),
        (0.0, 0.35, None),
        (17.863, 0.34, 1.84666),
        (3.027, 1.06, 1.883),
        (-5.756, 0.26, None),  # 15
        (-19.045, 0.29, 1.84666),
        (2.525, 1.06, 1.883),
        (-9.983, d18, None),
        (-5.582, 0.36, 1.6779),
        (-4.161, d20, None),  # 20
        (0.0, 0.39, 1.51633),
        (0.0, 0.01, 1.51),
        (0.0, 0.39, 1.61061),
        (0.0, 0.0, None),  # 24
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
