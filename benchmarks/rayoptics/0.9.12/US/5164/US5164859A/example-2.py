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
    1: (11.52, 8.55),
    2: (3.26, 50.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.929002e-05, 2.2079505e-07, 1.1889496e-08),
    11: (0.0, 8.871941e-05, 3.7454732e-07, 5.1216085e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-319.19, 1.2, 1.73077),  # 1
        (26.067, 2.1, None),
        (-26.975, 1.2, 1.83481),
        (-185.357, 0.5, None),
        (60.532, 6.7, 1.69895),  # 5
        (-58.445, 1.19, None),
        (14.343, 6.69, 1.48749),
        (-11.421, 1.2, 1.80518),
        (-16.327, 0.1, None),
        (-102.627, 1.5, 1.49186),  # 10
        (-48.561, d11, None),
        (-31.576, 2.95, 1.80518),
        (-15.331, 2.16, None),
        (-13.511, 1.35, 1.834),
        (-32.718, 2.41, None),  # 15
        (-14.205, 1.4, 1.834),
        (-49.509, d17, None),  # 17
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
