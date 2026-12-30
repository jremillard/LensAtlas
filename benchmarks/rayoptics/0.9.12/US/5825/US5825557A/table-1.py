"""Zoom lens, 7 elements, 39.25 to 124.95 mm, f/3.5 to 11.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.5, 9.51),
    2: (9.5, 28.89),
    3: (4.5, 80.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.16025, -0.00012216, -8.9406e-07, 9.4966e-10, -1.2275e-10),
    9: (-18.87734, 0.00010805, 2.8167e-06, -7.3905e-08, 2.8109e-10),
    10: (-6580.924, 0.0001751, -2.2087e-06, 1.0913e-08, -2.8647e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-13.309, 1.1, 1.62041),  # 1
        (-21.895, 0.5, None),
        (44.218, 2.0, 1.49023),
        (-65.081, 0.85, None),
        (75.255, 0.86, 1.883),  # 5
        (16.068, 0.19, None),
        (14.904, 5.0, 1.48749),
        (-11.725, d8, None),
        (-36.855, 1.3, 1.49023),
        (189.549, 0.3, None),  # 10
        (34.684, 3.2, 1.5927),
        (-51.099, 3.6, None),
        (-10.743, 1.3, 1.713),
        (-101.739, d14, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
