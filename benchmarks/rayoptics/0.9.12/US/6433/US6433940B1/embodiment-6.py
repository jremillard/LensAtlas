"""Zoom lens, 10 elements, 39.00131 to 154.972 mm, f/5.07 to 12.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d18
    1: (2.42919, 13.07736, 8.50048),
    2: (12.47865, 6.48724, 29.49424),
    3: (17.14445, 2.5, 71.39986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.0134, 3.5513e-05, -3.5589e-07, 1.3077e-08, -2.3711e-10),
    12: (-1.1562, 5.3599e-05, 1.8661e-07, -1.5844e-09, 1.0255e-11),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-55.282, 1.2, 1.84666),  # 1
        (-120.9191, 0.2, None),
        (22.8989, 2.6969, 1.497),
        (-293.2573, d4, None),
        (-18.495, 1.2226, 1.8044),  # 5
        (12.9349, 3.6678, 1.7552),
        (-50.3791, 0.5546, None),
        (0.0, 2.8591, None),
        (16.987, 2.6078, 1.80809),
        (10.5546, 3.973, 1.51633),  # 10
        (-16.4665, d11, None),
        (-30.5029, 0.25, 1.52288),
        (-39.6951, 1.0, 1.7725),
        (235.628, 0.2, None),
        (47.5727, 3.0797, 1.80809),  # 15
        (-115.6313, 3.929, None),
        (-15.082, 1.5, 1.7725),
        (-8611.4904, d18, None),  # 18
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
