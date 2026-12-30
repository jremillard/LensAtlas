"""Camera lens, 7 elements, 12.29 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (1e10, 1.5661, 14.766736),
    2: (151.62, 0.32377, 16.009076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.4762, -6.5417e-05, -4.1244e-06, 2.8294e-09, 0.0, 0.0),
    4: (-0.8336, 0.00034152, -4.1284e-06, 1.1244e-07, -6.1611e-09, 1.0339e-10),
    12: (-1.0884, 5.1215e-05, 6.2967e-07, 8.1825e-09, 2.3403e-11, -2.8727e-13),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (22.054, 1.3, 1.48749),  # 1
        (10.173, 0.669, None),
        (7.579, 1.5, 1.51633),
        (4.5, 7.473, None),
        (14.326, 1.381, 1.80518),  # 5
        (16.51, 2.988, None),
        (0.0, 1.0, None),
        (16.505, 2.175, 1.56384),
        (-16.018, 6.001, None),
        (-12.667, 0.8, 1.84666),  # 10
        (38.302, 3.728, 1.6935),
        (-12.953, d12, None),
        (40.714, 3.035, 1.883),
        (-96.244, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
