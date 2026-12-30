"""Projection lens, 5 elements, 1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-885.20352, 0.0290659, 1.91407, -2.76671, 0.899024, 0.840807, 0.422606, -3.12443, -0.076229, -0.865233, 11.8515, 19.1634, -49.7581, 8.26526, 9.65611),
    2: (0.77313, 0.0467163, 2.05579, -2.15195, -0.325343, 4.5337, -3.04617, 2.72758, 4.10609, -51.3537, -225.821, -15.536, 1273.74, 3527.33, -7794.78),
    4: (0.0, 0.0, 0.106453, -1.26085, 3.19168, -1.52412, -6.80541, 12.4574, -5.43317, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, 0.100878, 0.061516, -1.02472, 2.34889, 1.08831, -7.49129, 6.4516, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-60.973, 0.166, 1.491),  # 1
    (0.951, 1.231, None),
    (0.0, 0.842, None),
    (-3.441, 0.373, 1.491),
    (-1.053, 0.663, None),  # 5
    (7.976, 0.396, 1.5891),
    (-1.636, 0.006, None),
    (2.076, 0.41, 1.5891),
    (-1.958, 0.063, 1.8052),
    (2.302, 0.628, None),  # 10
    (0.0, 1.366, 1.5163),
    (0.0, -0.0008029172, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
