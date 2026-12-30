"""Zoom lens for an instant camera, 78-148 mm, F/8-14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (35.376, 0.016, 115.113),
    2: (15.339, 7.402, 115.131),
    3: (4.443, 14.944, 115.168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.3493e-06, -1.9966e-08, 4.8102e-11, 5.6056e-15, -2.5309e-16, 3.0932e-19),
    3: (0.0, -1.7524e-05, -2.7058e-08, -1.5959e-10, 1.5065e-13, -5.6647e-16, -1.1933e-17),
    4: (-1.0, -2.0584e-06, -2.089e-08, -4.4171e-11, -2.0239e-13, -6.8139e-16, 4.378e-18),
    7: (0.0, -1.9145e-05, -1.0011e-07, 2.8882e-10, -2.4453e-12, -4.9412e-14, -3.9265e-16),
    8: (0.0, -1.5868e-05, -2.314e-08, -4.7459e-10, 1.8169e-12, -8.6775e-15, -4.4529e-16),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-102.1942, 2.25, 1.48914),  # 1
        (30.5801, d2, None),
        (36.8083, 17.79691, 1.49354),
        (-20.8846, 4.7805, None),
        (-19.0006, 2.69758, 1.72311),  # 5
        (-50.7864, 0.09, None),
        (-122.7282, 4.38399, 1.49354),
        (-18.6433, d8, None),
        (99.5783, 1.12049, 1.64304),
        (24.7527, d10, None),  # 10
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
