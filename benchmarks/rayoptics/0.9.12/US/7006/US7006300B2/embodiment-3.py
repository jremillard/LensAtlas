"""Zoom lens, 6 elements, 1 to 3.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.353, 0.6, 0.1494),
    2: (0.044, 2.965, 0.1494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.002612, 0.1111, -0.09294, 0.04544, 9.413e-05),
    2: (-0.6549, 0.1071, 0.4717, -0.9638, 0.9812),
    6: (-0.1609, 0.05526, 0.6208, 1.867, 3.042),
    7: (-0.002083, 0.7986, 1.26, 8.837, 25.21),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-4.0105, 0.1282, 1.5084),  # 1
        (0.7301, 0.3554, None),
        (1.1952, 0.2, 1.845),
        (1.7611, d4, None),
        (0.0, 0.0233, None),  # 5
        (0.701, 0.5308, 1.5084),
        (-2.6552, 0.0233, None),
        (2.1641, 0.3679, 1.8221),
        (-0.8567, 0.2289, 1.845),
        (0.7858, d10, None),  # 10
        (2.9886, 0.3824, 1.845),
        (-3.555, 0.2051, None),
        (0.0, 0.1026, 1.5168),
        (0.0, d14, None),  # 14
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
