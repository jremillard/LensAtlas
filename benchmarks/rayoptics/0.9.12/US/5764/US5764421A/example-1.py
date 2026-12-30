"""Zoom lens, 8 elements, 24.7 to 43.6 mm, f/4.12 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (17.0576, 8.5961, 10.296),
    2: (11.3276, 4.1328, 20.507),
    3: (3.5774, 1.5053, 30.886),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.9123e-05, 6.3965e-07, 1.0293e-08),
    11: (0.0, 9.9357e-05, 4.6137e-07, 4.1321e-09),
    13: (0.0, 9.9122e-06, 1.814e-07, -9.656e-10),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (152.1416, 1.8, 1.6172),  # 1
        (18.8142, 5.815, None),
        (24.3471, 3.1, 1.84666),
        (35.6336, d4, None),
        (12.607, 3.928, 1.56873),  # 5
        (-538.1373, 0.984, None),
        (0.0, 1.5, None),
        (-12.8887, 1.484, 1.7555),
        (-213.5174, 1.051, None),
        (59.5886, 3.415, 1.6779),  # 10
        (-16.9057, 0.5, None),
        (-35.2664, 1.493, 1.788),
        (-28.7694, d13, None),
        (-27.6818, 2.6, 1.84666),
        (-17.622, 3.378, None),  # 15
        (-15.8119, 1.48, 1.816),
        (-305.6022, d17, None),  # 17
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
