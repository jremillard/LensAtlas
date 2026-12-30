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
    1: (17.371, 6.956255),
    2: (8.019, 31.478731),
    3: (2.334, 72.667812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -5.1694e-05, -3.5383e-07, -2.0377e-09, 2.8897e-12, 0.0),
    7: (0.0, 3.563e-05, 4.9508e-09, 6.0186e-09, -7.1264e-11, 3.3744e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (17.746, 2.0, 1.49241),  # 1
        (12.174, 6.6, None),
        (61.82, 5.4, 1.7552),
        (25.407, 6.1, 1.56873),
        (-15.319, 1.0, None),  # 5
        (0.0, d6, None),
        (-42.641, 3.5, 1.58423),
        (-25.256, 5.1, None),
        (-12.304, 1.6, 1.72916),
        (-52.821, d10, None),  # 10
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
