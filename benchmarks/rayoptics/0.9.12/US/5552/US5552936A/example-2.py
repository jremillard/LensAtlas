"""Zoom lens, 2 elements, 28.84 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (9.3, 30.84),
    2: (1.5, 37.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (176.95278, 0.0002756456, -2.92709e-06, 1.24819e-08),
    2: (-27.94468, 0.000623202, -4.75034e-06, -6.26095e-10),
    3: (-0.9882692, 0.001036058, 0.000121024, -3.03968e-06),
    4: (6.6914645, 0.0004715, 0.000147725, 1.63473e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (-124.1687, 1.5, 1.49244),  # 1
        (21.4086, d2, None),
        (5.1707, 3.0, 1.49244),
        (9.1068, d4, None),  # 4
    ]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = table[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)], first=1))
radius, thickness, index = table[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (table[3][0], 0.0, None)], first=3))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
