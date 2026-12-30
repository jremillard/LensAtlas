"""Zoom lens for a small sensor, 10 elements, 1 to 4.76775 mm, f/1.86 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (5.60273, 0.33898, 0.424),
    2: (2.21683, 1.78337, 0.424),
    3: (0.33898, 5.60273, 0.424),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0049835, -7.2532e-05, 6.1279e-05),
    19: (0.0, 0.032862, -0.017713, 0.006619),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (4.4814, 0.2203, 1.755),  # 1
        (1.7086, 1.0685, None),
        (-5.4095, 0.1864, 1.48749),
        (3.1858, 0.0254, None),
        (2.8, 0.5179, 1.84666),  # 5
        (6.7296, d6, None),
        (0.0, 0.1695, None),
        (6.3456, 0.4568, 1.755),
        (-5.0365, 0.1695, 1.84666),
        (-8.5438, 0.0254, None),  # 10
        (1.9093, 0.7975, 1.56384),
        (-4.4635, 1.3384, 1.801),
        (1.4288, 0.256, None),
        (10.687, 0.3775, 1.48749),
        (-5.6077, 0.0254, None),  # 15
        (2.0229, 0.4397, 1.691),
        (4.8291, d17, None),
        (2.9661, 0.4008, 1.66547),
        (18.395, 0.1525, None),
        (0.0, 0.5661, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
