"""Zoom lens, 8 elements, 4.49823 to 12.9002 mm, f/2.5234 to 4.5401. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d12, d14, d20
    1: (13.32311, 1.72237, 1.2, 1.209108),
    2: (4.84747, 9.30698, 0.6, 1.217837),
    3: (1.5, 15.42999, 1.2, 1.208061),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00034145, -1.1843e-05, 5.7153e-07),
    8: (0.0, -0.00065802, 1.2613e-05, -1.8636e-06),
    15: (0.0, -0.00053407, 2.0151e-05, -1.273e-06),
}  # fmt: skip


def rows(d6, d12, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (18.097, 0.7, 1.7725),  # 1
        (5.802, 2.1, None),
        (-177.9703, 1.1, 1.6935),
        (51.8035, 0.2, None),
        (10.6733, 1.6, 1.84666),  # 5
        (18.0845, d6, None),
        (0.0, 1.2, None),
        (7.2593, 1.7, 1.8061),
        (-18.3091, 0.2, None),
        (15.609, 1.5, 1.7725),  # 10
        (-43.4179, 0.6, 1.84666),
        (5.1331, d12, None),
        (-41.6479, 1.5, 1.48749),
        (-10.1261, d14, None),
        (7.2826, 1.5, 1.48749),  # 15
        (50.0, 0.5, None),
        (0.0, 1.6, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
