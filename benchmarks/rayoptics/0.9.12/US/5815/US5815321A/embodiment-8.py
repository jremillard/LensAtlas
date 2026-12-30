"""Zoom lens, 13 elements, 22.5 to 85 mm, f/4.1 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23, d25
    1: (2.0, 10.915, 5.4, 2.0, 27.754955),
    2: (12.94, 4.859, 1.21, 12.79, 30.676741),
    3: (21.113, 1.81, 0.77, 14.33, 33.721307),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-0.9, -7.1812e-05, -2.8122e-07, 8.4356e-12, -1.0626e-11, 4.3861e-14),
    24: (-0.9, -4.7694e-07, -1.801e-09, 3.3985e-11, 2.6742e-13, 7.5806e-16),
    25: (-0.9, -2.635e-07, -3.5172e-09, -6.0502e-11, -1.3052e-13, 6.1965e-15),
}  # fmt: skip


def rows(d5, d13, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (95.973, 1.3, 1.8335),  # 1
        (45.93, 6.1, 1.58913),
        (-702.662, 0.1, None),
        (28.536, 4.5, 1.7545),
        (57.563, d5, None),  # 5
        (37.359, 1.1, 1.834),
        (9.31, 5.09, None),
        (-31.835, 1.0, 1.7545),
        (21.879, 0.1, None),
        (16.683, 3.7, 1.7985),  # 10
        (-53.142, 0.92, None),
        (-16.181, 1.3, 1.6968),
        (-48.613, d13, None),
        (0.0, 0.8, None),
        (25.67, 3.35, 1.6228),  # 15
        (-25.589, 0.1, None),
        (24.697, 5.0, 1.51742),
        (-12.261, 1.34, 1.80741),
        (62.995, d19, None),
        (29.336, 4.76, 1.51742),  # 20
        (-17.73, 1.62, None),
        (-128.799, 1.44, 1.8075),
        (33.411, d23, None),
        (-79.926, 1.2, 1.7545),
        (-97.712, d25, None),  # 25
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
