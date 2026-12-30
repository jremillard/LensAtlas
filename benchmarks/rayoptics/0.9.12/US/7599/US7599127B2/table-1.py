"""Zoom lens, 5 elements, 5.95 to 17.2 mm, f/2.91 to 4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (12.61817, 7.6598, 1.961618),
    2: (6.60987, 10.31884, 1.961647),
    3: (1.0219, 17.46775, 1.961649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5059, -0.000136, -2.7498e-06, -3.5593e-07, 2.6067e-09),
    5: (-0.2256, -0.0003025, -1.6176e-05, 1.432e-14, 1.5867e-16),
    6: (-752.1888, 1.5083e-05, 1e-12, 1e-14, 1e-16),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (79.2937, 1.0287, 1.806098),  # 1
        (4.4955, 1.7775, None),
        (8.0972, 1.3, 1.84666),
        (19.2129, d4, None),
        (4.9081, 1.8, 1.63246),  # 5
        (-65.8043, 0.5, None),
        (0.0, 0.6263, None),
        (-7147.4835, 0.8, 1.85026),
        (4.7657, 0.3, None),
        (8.7802, 1.4, 1.618),  # 10
        (-9.6008, d11, None),
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d15, None),  # 15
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
