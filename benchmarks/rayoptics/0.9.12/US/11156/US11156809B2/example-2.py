"""Lens for one eye of a stereo endoscope, 11 elements, 1.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.096  # no value depends on it

POSITIONS = {  # object distance, d19, d21
    1: (28.0, 0.37, 1.75),
    2: (48.0, 0.92, 1.2),
    3: (82.0, 1.47, 0.65),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00558907, 0.0039511),
    11: (0.0, -0.00168689, 0.0),
    16: (0.0, -0.00075688, 0.0),
    17: (0.0, -0.00186174, 0.0),
    19: (0.0, 0.00611973, 0.0),
    21: (0.0, 0.00249472, 0.0),
}  # fmt: skip


def rows(d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.46, 1.76823),  # 1
        (0.0, 0.28, None),
        (0.0, 0.46, 1.883),
        (4.503, 0.65, None),
        (-3.438, 0.28, 1.64),  # 5
        (3.997, 0.23, None),
        (19.148, 0.75, 1.883),
        (-5.571, 0.28, 1.497),
        (88.858, 0.65, 1.883),
        (-31.612, 0.53, None),  # 10
        (9.769, 0.65, 1.883),
        (-9.207, 0.28, None),
        (0.0, 0.28, None),
        (5.891, 0.32, 1.92286),
        (2.706, 1.11, 1.8061),  # 15
        (-6.303, 0.37, None),
        (13.686, 0.74, 1.8061),
        (-3.236, 0.28, 1.84666),
        (20.792, d19, None),
        (-4.524, 0.37, 1.8061),  # 20
        (-3.783, d21, None),
        (0.0, 0.37, 1.51633),
        (0.0, 0.02, 1.51),
        (0.0, 0.37, 1.61061),
        (0.0, 0.0, None),  # 25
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
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
