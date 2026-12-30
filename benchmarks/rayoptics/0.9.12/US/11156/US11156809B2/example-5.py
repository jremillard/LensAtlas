"""Lens for one eye of a stereo endoscope, 8 elements, 2.005 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d16, d18
    1: (47.4, 0.62, 1.77),
    2: (74.4, 0.96, 1.43),
    3: (135.3, 1.3, 1.09),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.158, 0.00228893, 0.0),
    12: (0.0, -0.00403825, 0.0),
    13: (0.0, 0.00233195, 0.000297252),
    17: (0.0, 0.00120236, -0.000376364),
    18: (0.0, 0.00263004, -0.000315932),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.68, 1.76823),  # 1
        (0.0, 0.41, None),
        (5.543, 0.68, 1.883),
        (2.706, 1.35, None),
        (-5.999, 0.41, 1.72916),  # 5
        (5.069, 0.54, None),
        (-23.653, 1.87, 1.883),
        (-5.645, 0.14, None),
        (6.84, 2.14, 1.883),
        (-44.61, 0.41, None),  # 10
        (0.0, 0.54, None),
        (-5.491, 1.35, 1.8061),
        (-3.788, 0.53, None),
        (33.574, 0.47, 1.92286),
        (3.653, 1.49, 1.7865),  # 15
        (-5.011, d16, None),
        (-10.86, 0.54, 1.883),
        (-8.339, d18, None),
        (0.0, 0.54, 1.51633),
        (0.0, 0.03, 1.51),  # 20
        (0.0, 0.54, 1.61061),
        (0.0, 0.0, None),  # 22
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
