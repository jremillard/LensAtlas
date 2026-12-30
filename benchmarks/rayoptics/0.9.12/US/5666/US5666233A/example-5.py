"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.082, 7.513304),
    2: (7.549, 31.27596),
    3: (2.427, 70.68974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00010556, -3.206e-07, -4.9931e-09, 6.3447e-11),
    2: (0.0, -1.6884e-05, 4.5572e-07, -1.0141e-08, 1.915e-10),
    7: (0.0, 3.1609e-05, 2.4835e-07, 2.6386e-10, -1.4242e-12),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (46.676, 2.0, 1.49241),  # 1
        (48.306, 1.9, None),
        (0.0, 2.8, 1.834),
        (21.698, 9.1, 1.62041),
        (-14.861, 1.0, None),  # 5
        (0.0, d6, None),
        (-47.791, 3.0, 1.69895),
        (-28.022, 4.9, None),
        (-12.369, 1.8, 1.7725),
        (-57.93, d10, None),  # 10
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
