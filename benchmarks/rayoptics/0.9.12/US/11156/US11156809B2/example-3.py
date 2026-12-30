"""Lens for one eye of a stereo endoscope, 7 elements, 1.997 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d11, d14
    1: (34.2, 0.89, 0.82),
    2: (52.4, 0.79, 0.92),
    3: (114.0, 0.69, 1.02),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.284, 0.00168509, -0.00160078),
    10: (0.0, -0.00336652, -0.000166125),
    11: (0.0, 0.00459119, -0.000235695),
}  # fmt: skip


def rows(d11, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.57, 1.76823),  # 1
        (0.0, 0.57, None),
        (0.0, 0.57, 1.883),
        (1.824, 0.91, None),
        (-18.683, 2.72, 1.497),  # 5
        (-7.381, 0.11, None),
        (5.073, 1.6, 1.8061),
        (-16.634, 0.34, None),
        (0.0, 0.34, None),
        (45.292, 1.37, 1.7645),  # 10
        (-4.718, d11, None),
        (18.854, 0.4, 1.89286),
        (2.28, 1.14, 1.59522),
        (-22.92, d14, None),
        (8.328, 1.14, 1.883),  # 15
        (13.94, 0.68, None),
        (0.0, 0.46, 1.51633),
        (0.0, 0.02, 1.51),
        (0.0, 0.46, 1.61061),
        (0.0, 0.0, None),  # 20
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
