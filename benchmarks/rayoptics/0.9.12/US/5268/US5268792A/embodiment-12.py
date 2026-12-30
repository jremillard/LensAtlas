"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (2.351, 15.657, 6.0),
    2: (0.963, 13.467, 15.066),
    3: (1.689, 14.601, 9.843),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -1.575e-05, -3.731e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-23.281, 1.0, 1.71615),  # 1
        (-77.986, 1.1, None),
        (-18.509, 1.0, 1.48914),
        (125.143, d4, None),
        (66.113, 1.933, 1.58563),  # 5
        (-19.864, 0.2, None),
        (13.664, 3.0, 1.51872),
        (-13.716, 2.5, 1.81265),
        (-32.071, 0.5, None),
        (0.0, d10, None),  # 10
        (-7.949, 1.2, 1.49354),
        (-13.964, d12, None),
        (0.0, 4.1, None),  # 13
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
lens = build(table)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
