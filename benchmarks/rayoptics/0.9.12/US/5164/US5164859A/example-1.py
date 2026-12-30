"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (11.48, 8.55),
    2: (3.25, 50.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 6.2440672e-05, 1.2003571e-07, 1.6918644e-08),
    11: (0.0, 7.8101779e-05, 2.2049808e-07, 5.3000777e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (1000.0, 1.2, 1.73077),  # 1
        (27.138, 2.12, None),
        (-22.52, 1.2, 1.83481),
        (-158.449, 0.5, None),
        (76.8, 6.06, 1.69895),  # 5
        (-45.058, 0.94, None),
        (14.953, 6.49, 1.48749),
        (-10.946, 1.2, 1.80518),
        (-15.898, 0.1, None),
        (-141.243, 1.5, 1.49186),  # 10
        (-47.824, d11, None),
        (-34.205, 3.03, 1.80518),
        (-15.252, 2.04, None),
        (-13.151, 1.35, 1.834),
        (-34.003, 2.37, None),  # 15
        (-14.451, 1.4, 1.834),
        (-52.442, d17, None),  # 17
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
