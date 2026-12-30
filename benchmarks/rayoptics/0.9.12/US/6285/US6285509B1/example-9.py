"""Projection zoom lens for a liquid crystal projector, 11 elements, 70.1 to 98.1 mm, f/2 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d19, d23
    1: (25.47, 21.04, 25.17, 1.29, 13.0004),
    2: (13.54, 26.12, 23.36, 9.95, 13.0039),
    3: (1.62, 36.06, 18.7, 16.59, 13.008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.000521225, 5.81857e-07, 5.79549e-11, 3.812e-14, 8.94808e-18),
}  # fmt: skip


def rows(d6, d11, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (79.761, 3.2, 1.49171),  # 1
        (40.786, 45.08, None),
        (-96.749, 3.0, 1.60311),
        (118.572, 0.91, None),
        (167.569, 5.57, 1.84666),  # 5
        (-317.929, d6, None),
        (82.176, 10.49, 1.7725),
        (-169.256, 0.3, None),
        (123.01, 9.8, 1.713),
        (-96.305, 2.4, 1.84666),  # 10
        (168.347, d11, None),
        (-77.066, 2.4, 1.51633),
        (94.391, d13, None),
        (1508.559, 10.74, 1.6968),
        (-64.19, 3.78, None),  # 15
        (-49.005, 3.6, 1.84666),
        (-80.34, 5.04, None),
        (-6685.012, 7.07, 1.60311),
        (-146.005, d19, None),
        (122.415, 8.93, 1.60311),  # 20
        (-5136.739, 21.0, None),
        (0.0, 60.0, 1.51633),
        (0.0, d23, None),  # 23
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
