"""Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (17.20936, 8.619345),
    2: (8.27679, 31.732008),
    3: (2.7119, 68.830411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1639, -0.00013336, -2.082e-07, -1.9217e-09, 5.7442e-11),
    4: (-0.0675, -8.6345e-05, 2.7806e-07, -2.0476e-09, 7.3824e-11),
    9: (0.0, 3.4624e-05, 1.0551e-07, 1.9772e-09, -1.1562e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (27.6322, 1.5, 1.6968),  # 1
        (18.1887, 1.769, None),
        (30.771, 2.0, 1.49241),
        (34.4125, 6.39, None),
        (47.9248, 3.0342, 1.84666),  # 5
        (20.1108, 7.3682, 1.60729),
        (-17.7621, 1.0, None),
        (0.0, d8, None),
        (-102.8261, 3.6, 1.57501),
        (-28.7961, 4.4758, None),  # 10
        (-12.5451, 1.6, 1.6968),
        (-144.4459, d12, None),  # 12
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
