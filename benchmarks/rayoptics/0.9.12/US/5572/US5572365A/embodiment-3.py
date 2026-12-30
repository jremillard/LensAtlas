"""Zoom lens, 10 elements, 39.3 to 130 mm, f/4 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17, d19
    1: (2.69, 14.66, 0.7, 9.037476),
    2: (10.23, 7.11, 6.02, 24.705809),
    3: (15.46, 1.89, 24.92, 47.608094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.3919e-05, 5.3053e-08, -2.2544e-10, 0.0),
    14: (0.0, 5.018e-05, 1.0199e-08, 1.6505e-10, -1.8065e-12),
}  # fmt: skip


def rows(d4, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-35.619, 1.4, 1.84666),  # 1
        (-44.207, 0.1, None),
        (40.948, 3.36, 1.48749),
        (-63.617, d4, None),
        (-16.878, 1.4, 1.7725),  # 5
        (21.666, 2.23, 1.80518),
        (45.29, 0.2, None),
        (20.528, 1.4, 1.68893),
        (11.947, 4.45, 1.58913),
        (-73.237, 0.2, None),  # 10
        (50.577, 3.41, 1.5924),
        (-18.709, 0.9, None),
        (0.0, d13, None),
        (-158.193, 3.02, 1.58547),
        (-28.623, 3.37, None),  # 15
        (-12.699, 1.5, 1.7725),
        (177.098, d17, None),
        (50.479, 2.0, 1.80518),
        (59.769, d19, None),  # 19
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
