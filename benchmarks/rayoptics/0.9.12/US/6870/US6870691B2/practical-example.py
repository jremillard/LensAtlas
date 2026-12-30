"""Zoom lens with a shutter apart from the stop, digital camera, 1 to 2.86, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d7, d14, d18, d23
    1: (1e10, 3.183, 0.539, 1.837, -0.001314298),
    2: (1e10, 1.543, 3.213, 0.802, -4.48941e-05),
    3: (1e10, 0.119, 5.203, 0.237, 0.004212159),
    4: (35.578, 3.183, 0.493, 1.883, -0.001637497),
    5: (35.578, 1.543, 2.98, 1.035, -0.001683034),
    6: (35.578, 0.119, 4.444, 0.996, -0.00136639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.1018, -0.05144, 0.02054, -0.003549),
    2: (0.0, 0.1096, -0.001567, -0.02116, 0.03252),
    9: (0.0, -0.02208, 0.02277, -0.05647, -0.03952),
    10: (0.0, -0.001588, 0.03355, -0.09916, -0.004677),
    17: (0.0, -0.008225, -0.001018, 0.002186, 0.02652),
    18: (0.0, -0.000259, -0.005065, 0.007609, 0.02432),
}  # fmt: skip


def rows(d7, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (47.437, 0.237, 1.7725),  # 1
        (1.45, 0.522, None),
        (0.0, 1.494, 1.84666),
        (0.0, 0.368, None),
        (-2.299, 0.19, 1.7545),  # 5
        (2.255, 0.524, 1.83649),
        (-2.783, d7, None),
        (0.0, 0.024, None),
        (1.66, 0.324, 1.522),
        (28.521, 0.48, None),  # 10
        (11.947, 0.19, 1.84937),
        (1.301, 0.497, 1.48749),
        (-2.45, 0.1, None),
        (0.0, d14, None),
        (-1.705, 0.19, 1.84666),  # 15
        (-2.363, 0.024, None),
        (8.346, 0.402, 1.522),
        (-2.413, d18, None),
        (0.0, 0.356, 1.5168),
        (0.0, 0.119, None),  # 20
        (0.0, 0.142, 1.5168),
        (0.0, 0.119, None),
        (0.0, d23, None),  # 23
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
out["image_2"] = focus(lens)
out["image_3"] = focus(lens)
out["image_4"] = focus(lens)
out["image_5"] = focus(lens)
out["image_6"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
