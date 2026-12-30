"""Wide-angle projection lens for a mirror chip, 11.28 mm, F/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.068172, -9.034348e-07, 2.14036e-09, -1.175769e-12, 2.708077e-16),
    2: (-1.161402, -4.055402e-07, -5.427e-10, 8.850174e-12, -1.234473e-14),
    12: (-6729.736862, -4.477155e-05, -1.779039e-07, 1.971636e-09, -1.147868e-11),
    20: (1.456989, 4.90962e-06, 2.77052e-09, 2.10359e-11, 3.6095e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.822, 5.0, 1.490901),  # 1
    (24.186, 12.13, None),
    (59.369, 2.0, 1.62041),
    (21.691, 12.58, None),
    (-32.19, 2.0, 1.744),  # 5
    (31.969, 4.46, None),
    (298.82, 4.99, 1.84666),
    (-50.963, 0.52, None),
    (31.151, 7.49, 1.65412),
    (-144.61, 23.39, None),  # 10
    (0.0, 7.6, None),
    (-526.002, 0.1, 1.5202),
    (5513.648, 4.84, 1.497),
    (-12.03, 0.5, None),
    (-12.099, 2.0, 1.7552),  # 15
    (25.096, 6.93, 1.497),
    (-24.778, 0.51, None),
    (-85.7, 5.52, 1.497),
    (-23.628, 0.1, 1.5202),
    (-26.797, 0.5, None),  # 20
    (186.0, 6.04, 1.84666),
    (-39.674, 5.0, None),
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
