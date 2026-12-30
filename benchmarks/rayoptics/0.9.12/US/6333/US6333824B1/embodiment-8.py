"""Zoom lens, 7 elements, 28.67 to 78.86 mm, f/4.6 to 12.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13
    1: (9.5127, 8.31243),
    2: (4.2, 26.89056),
    3: (0.9, 58.62645),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00024953, -4.3594e-06, -1.0576e-09),
    9: (-2.1815, 0.00013309, 1.6863e-06, 1.0558e-08),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-37.6299, 1.2, 1.79952),  # 1
        (1394.2381, 0.2, None),
        (22.9698, 1.5, 1.52542),
        (22.4541, 3.4401, None),
        (28.6292, 1.2, 1.72342),  # 5
        (11.0958, 3.1401, 1.58913),
        (-11.0958, 0.95, None),
        (0.0, d8, None),
        (-28.5717, 0.3, 1.5254),
        (-39.3868, 2.0847, 1.57501),  # 10
        (-17.5385, 3.5974, None),
        (-7.9193, 1.3, 1.72916),
        (-29.8254, d13, None),  # 13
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
