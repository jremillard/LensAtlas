"""Wide projection lens with a folding mirror, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it
DISTANCE = 580.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-38.766129, -1.866192e-08, 9.526963e-13, -2.852074e-17, 4.292796e-22, -2.327975e-27),
    5: (-0.663836, -3.00057e-05, 2.916595e-07, -2.135367e-09, 6.889318e-12, -1.00563e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (185.294, 0.0, "mirror"),  # 1
    (0.0, -50.0, None),
    (-42.797, -3.0, 1.62296),
    (-22.0, -3.5, 1.491756),
    (-10.062, -31.968, None),  # 5
    (-267.259, -1.5, 1.7725),
    (-6.135, -5.2, 1.62004),
    (25.162, -1.5, 1.7725),
    (38.12, -4.719, None),
    (33.5482, -1.8, 1.713),  # 10
    (656.534, -0.812, None),
    (34.162, -4.33, 1.497),
    (12.895, -0.147, None),
    (-110.286, -7.906, 1.497),
    (17.386, -0.147, None),  # 15
    (-77.574, -8.937, 1.497),
    (16.662, -1.6, 1.80518),
    (119.663, -0.147, None),
    (-32.5, -5.22, 1.497),
    (234.781, -2.2, None),  # 20
    (0.0, -18.486, 1.5168),
    (0.0, -0.84, None),
    (0.0, -1.05, 1.48749),
    (0.0, -1.11, None),  # 24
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
