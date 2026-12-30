"""Zoom lens, 8 elements, 39.137 to 111.532 mm, f/3.7 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.449, 7.97, 20.395, 7.0),
    2: (17.305, 2.643, 9.867, 25.1),
    3: (26.762, 1.373, 1.679, 55.398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (48.419, -0.0002275, 1.694e-06, -3.023e-08, 1.308e-10),
    10: (-46.807, -4.216e-05, 1.012e-07, 1.337e-09, -5.462e-11),
    12: (-0.061, -2.822e-06, 2.079e-07, -5.164e-09, 5.463e-11),
    14: (1.183, -2.858e-06, 2.219e-09, 1.172e-10, 2.822e-13),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.361, 1.1, 1.71771),  # 1
        (21.174, 1.175, None),
        (21.162, 3.733, 1.6685),
        (56.447, d4, None),
        (146.757, 0.8, 1.83767),  # 5
        (11.315, 3.083, 1.79941),
        (65.843, d7, None),
        (0.0, 3.279, None),
        (-57.247, 2.825, 1.80851),
        (36.332, 0.11, None),  # 10
        (44.96, 7.25, 1.69635),
        (-14.048, d12, None),
        (-41.748, 3.227, 1.84666),
        (-25.512, 1.776, None),
        (-18.728, 1.5, 1.6968),  # 15
        (115.128, d16, None),  # 16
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
