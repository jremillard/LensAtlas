"""Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.145, 2.9, 0.926, 1.092),
    2: (2.129, 0.919, 0.255, 1.763),
    3: (2.9, 0.145, 1.171, 0.848),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.13486, -0.0180352, -0.0054577, 0.0),
    17: (0.21158, -0.0339311, -0.00406139, 0.0023976),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (10.3075, 0.145, 1.92286),  # 1
        (4.0794, 0.545, 1.6968),
        (-72.8238, 0.036, None),
        (3.9157, 0.376, 1.883),
        (15.2199, d5, None),  # 5
        (15.2199, 0.073, 1.883),
        (1.4668, 0.305, None),
        (-1.5816, 0.073, 1.8042),
        (1.4531, 0.32, 1.84666),
        (-7.3405, d10, None),  # 10
        (0.0, 0.364, None),
        (1.5139, 1.273, 1.68893),
        (-6.5615, 0.273, 1.92286),
        (1.6, 0.12, None),
        (2.9631, 0.331, 1.62041),  # 15
        (-4.6916, d16, None),
        (1.7076, 0.509, 1.48749),
        (-6.6938, d18, None),
        (0.0, 0.373, 1.55671),
        (0.0, 0.704, None),  # 20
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
