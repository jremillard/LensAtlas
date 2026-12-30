"""Zoom lens, 7 elements, 39 to 195.7 mm, f/4.5 to 12.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d13
    1: (2.5, 4.5, 15.99, 9.312054),
    2: (14.45, 1.99, 6.2, 43.116254),
    3: (17.45, 1.0, 2.78, 84.411147),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 7.1252e-05, -1.4086e-07, 0.0),
    10: (0.0, 5.1542e-05, -7.3993e-07, 8.6383e-09),
    11: (0.0, -4.8855e-05, -3.3759e-07, 0.0),
}  # fmt: skip


def rows(d4, d6, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-35.287, 1.5, 1.84666),  # 1
        (-44.491, 0.1, None),
        (22.08, 3.0, 1.497),
        (323.124, d4, None),
        (-18.846, 1.0, 1.618),  # 5
        (36.62, d6, None),
        (17.807, 1.0, 1.84666),
        (14.088, 4.2, 1.58913),
        (-18.408, d9, None),
        (67.766, 3.0, 1.58547),  # 10
        (-63.481, 3.45, None),
        (-10.956, 1.5, 1.72916),
        (156.316, d13, None),  # 13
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
