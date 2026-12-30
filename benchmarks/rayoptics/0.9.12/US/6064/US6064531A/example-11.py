"""Zoom lens, 8 elements, 27.8 to 72.6 mm, f/4.53 to 9.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d15
    1: (1.464, 8.768, 7.296188),
    2: (9.421, 1.0, 41.072363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.61115, 0.000207866, -4.64123e-06, 1.09961e-06, -4.0948e-08),
    13: (-0.57518, 0.000151294, -1.4708e-09, 2.22744e-09, -4.06807e-11),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.001, 3.19, 1.54814),  # 1
        (34.01, 1.123, None),
        (73.387, 1.0, 1.84666),
        (24.053, d4, None),
        (0.0, 0.786, None),  # 5
        (-11.357, 1.0, 1.72916),
        (-32.139, 0.2, None),
        (22.892, 1.0, 1.84666),
        (14.691, 2.668, 1.58313),
        (-9.829, 1.384, None),  # 10
        (-8.229, 2.288, 1.69895),
        (-7.828, d12, None),
        (-10.639, 0.35, 1.52288),
        (-13.278, 1.5, 1.48749),
        (57.842, d15, None),  # 15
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
