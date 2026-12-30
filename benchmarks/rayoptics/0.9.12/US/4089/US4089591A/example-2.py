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
    (6.8925, 0.15481, 1.5481),  # 1
    (12.616, 0.02489, None),
    (14.218, 0.0703, 1.6177),
    (1.04932, 0.63893, None),
    (1.51081, 0.1775, 1.775),  # 5
    (5.9144, 0.04, None),
    (6.06707, 0.16525, 1.795),
    (-4.21976, 0.002756, None),
    (0.98495, 0.2398, 1.7882),
    (-14.218, 0.21082, 1.717),  # 10
    (0.85877, 0.20481, None),
    (-51.97363, 0.05237, 1.5481),
    (0.90361, 0.16263, None),
    (-0.82289, 0.04135, 1.7618),
    (0.95715, 0.20668, 1.7882),  # 15
    (-0.8168, 0.00276, None),
    (1.46297, 0.12128, 1.7882),
    (-2.14263, 0.71796, None),  # 18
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
