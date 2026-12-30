"""Wide-angle projection lens for a mirror chip, 11.2578 mm, F/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.068171, 3.704251e-07, -1.773038e-09, 2.586699e-12, -1.350369e-15),
    2: (-1.080023, -3.950647e-07, -1.071853e-08, 1.462552e-11, -1.035022e-14),
    12: (-6729.726862, -4.546386e-05, -1.908974e-07, 2.662512e-09, -2.171104e-11),
    20: (1.349085, 6.028083e-06, 5.573375e-09, 1.681841e-11, 5.542812e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (55.203, 5.0, 1.490901),  # 1
    (23.856, 7.977, None),
    (51.569, 2.0, 1.62041),
    (20.953, 14.07, None),
    (-33.488, 2.0, 1.744),  # 5
    (31.698, 4.65, None),
    (242.91, 5.5, 1.84666),
    (-56.232, 0.52, None),
    (32.267, 7.9, 1.65412),
    (-135.746, 24.87, None),  # 10
    (0.0, 7.5, None),
    (-1072.605, 0.1, 1.5202),
    (5513.648, 4.69, 1.497),
    (-12.467, 0.5, None),
    (-12.562, 2.0, 1.7552),  # 15
    (24.265, 7.07, 1.497),
    (-24.809, 0.5, None),
    (-75.256, 5.66, 1.497),
    (-22.694, 0.1, 1.5202),
    (-25.996, 0.5, None),  # 20
    (370.391, 6.07, 1.84666),
    (-36.397, 5.0, None),
    (0.0, 27.0, 1.5168),
    (0.0, 4.5, None),
    (0.0, 2.75, 1.472),  # 25
    (0.0, 1.55, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
