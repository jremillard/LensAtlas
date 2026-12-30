"""Zoom lens, 11 elements, 39.146 to 86.952 mm, f/2.9 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (1.007, 15.141, 7.794),
    2: (15.019, 1.0, 52.082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (1.03482375, 5.413655229e-05, 7.125278172e-08, 2.13321541e-09, -8.454640613e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-26.54, 1.82, 1.7552),  # 1
        (-42.5, 0.1, None),
        (1140.3, 2.06, 1.497),
        (-30.48, d4, None),
        (0.0, 3.87, None),  # 5
        (-34.954, 0.8, 1.6228),
        (10.0, 4.58, 1.81474),
        (106.232, 1.72, None),
        (-31.538, 3.91, 1.69895),
        (-91.1, 0.15, None),  # 10
        (469.1, 2.87, 1.6968),
        (-27.39, 0.12, None),
        (-331.57, 5.14, 1.497),
        (-11.925, 1.08, 1.84666),
        (-17.888, d15, None),  # 15
        (-1215.0, 2.64, 1.84666),
        (-45.0, 0.47, None),
        (-199.67, 1.4, 1.8042),
        (42.797, 6.62, None),
        (-19.423, 1.5, 1.8042),  # 20
        (-51.006, d21, None),  # 21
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
print(json.dumps(out))
