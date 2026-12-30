"""Zoom lens, 2 elements, 5.7 to 9 mm, f/2.8 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d8
    1: (29.5287, 8.89),
    2: (17.486, 9.22),
    3: (5.7525, 9.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1516737, 1.385374e-05, -1.697835e-08, -5.266036e-09, 3.782153e-11),
    4: (-1.295221, -0.001738955, 3.489194e-07, -9.707174e-06, 4.839873e-07),
    6: (-5.665858, 3.581239e-08, 6.469152e-11, 1.291338e-10, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (49.6171, 2.0, 1.49241),  # 1
        (13.542063, d2, None),
        (0.0, 2.488567, None),
        (-17.671258, 5.732219, 1.72342),
        (-6.190489, 2.742124, None),  # 5
        (71255.859478, 0.0, 1001.0),
        (0.0, 1.5, 1.49241),
        (0.0, d8, None),  # 8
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
