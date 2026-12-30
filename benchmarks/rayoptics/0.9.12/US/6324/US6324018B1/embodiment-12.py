"""Zoom lens, 16 elements, 28.987 to 241.855 mm, f/3.22 to 6.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 19.931, 12.035, 37.660658),
    2: (21.27, 9.482, 4.279, 66.579616),
    3: (36.37, 1.3, 0.9, 103.748745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 5.2471e-06, 2.0033e-08, -9.4788e-11, 3.9964e-13),
    30: (0.0, -2.2126e-05, -2.476e-08, -7.5236e-11, 1.7118e-14),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (95.785, 2.8, 1.84666),  # 1
        (56.422, 8.3, 1.48749),
        (-325.187, 0.1, None),
        (42.469, 5.15, 1.48749),
        (167.841, d5, None),  # 5
        (111.063, 1.6, 1.7725),
        (16.101, 5.0, None),
        (-74.892, 1.3, 1.7725),
        (46.973, 0.1, None),
        (27.898, 4.2, 1.80518),  # 10
        (-25.206, 1.0, 1.788),
        (-367.346, 1.52, None),
        (-26.653, 1.2, 1.816),
        (-195.5, d14, None),
        (0.0, 0.65, None),  # 15
        (60.8, 4.2, 1.497),
        (-40.057, 0.12, None),
        (35.528, 4.2, 1.48749),
        (-239.651, 2.0, None),
        (-37.077, 1.25, 1.84666),  # 20
        (-125.446, d21, None),
        (29.155, 5.0, 1.48749),
        (-133.855, 4.055, None),
        (250.0, 1.65, 1.7432),
        (58.886, 0.524, None),  # 25
        (69.851, 4.2, 1.52249),
        (-117.719, 0.15, None),
        (41.707, 4.3, 1.53172),
        (-120.492, 2.0, None),
        (-34.717, 1.5, 1.816),  # 30
        (149.827, d31, None),  # 31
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
