"""Camera lens, 10 elements, 1 mm, f/1.251. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    12: (-1.0, -1.1482231),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.2, 0.08, 1.6204),  # 1
    (2.9, 0.03, None),
    (3.1, 0.07, 1.618),
    (1.05, 0.59237, None),
    (1.50065, 0.132283, 1.7882),  # 5
    (6.00029, 0.035, None),
    (6.00029, 0.132283, 1.7882),
    (-4.18398, 0.002756, None),
    (0.98494, 0.239798, 1.7882),
    (-14.218, 0.210863, 1.7173),  # 10
    (0.85915, 0.204804, None),
    (-51.9475, 0.052372, 1.5481),
    (0.90361, 0.162631, None),
    (-0.82289, 0.041346, 1.7618),
    (0.95715, 0.20668, 1.7882),  # 15
    (-0.8168, 0.002756, None),
    (1.46297, 0.121, 1.7882),
    (-2.14303, 0.71796, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
