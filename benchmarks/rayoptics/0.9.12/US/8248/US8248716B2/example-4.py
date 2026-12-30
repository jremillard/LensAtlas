"""Camera lens, 9 elements, 10.711 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.53  # no value depends on it

POSITIONS = {  # object distance, d16, d18
    1: (1e10, 1.56416, 14.534982),
    2: (149.96, 0.48612, 15.613032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00020831, -2.8865e-06, 1.4553e-08, 0.0, 0.0),
    4: (0.0, 5.3524e-06, -1.0573e-06, -1.0958e-07, 9.0487e-10, 0.0),
    15: (0.0, -0.00015448, 2.4159e-06, -8.1475e-09, 0.0, 0.0),
    16: (0.0, 0.00010917, 4.135e-09, 5.6916e-08, -3.5194e-10, 3.676e-12),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.929, 1.3, 1.58913),  # 1
        (9.904, 4.536, None),
        (35.3, 1.5, 1.497),
        (8.309, 3.804, None),
        (10.73, 3.703, 1.90366),  # 5
        (113.647, 1.241, None),
        (-33.764, 0.7, 1.8081),
        (91.774, 2.189, 1.48749),
        (-15.848, 1.763, None),
        (0.0, 2.242, None),  # 10
        (-6.274, 0.7, 1.84666),
        (-24.483, 0.1, None),
        (334.732, 2.896, 1.72916),
        (-15.781, 0.1, None),
        (-34.786, 3.851, 1.58913),  # 15
        (-9.163, d16, None),
        (33.907, 3.312, 1.72916),
        (-200.0, d18, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
