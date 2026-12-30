"""Zoom lens, 13 elements, 28.8 to 106 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d19, d25
    1: (12.6861, 33.6506, 1.5, 13.0293, 38.201111),
    2: (10.668, 6.9961, 6.6764, 7.839, 51.617216),
    3: (1.3, 2.3777, 10.151, 1.5, 83.299491),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (0.0, -9.7947e-06, -1.081e-08, 1.1514e-10),
}  # fmt: skip


def rows(d6, d8, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (108.7323, 1.98, 1.7859),  # 1
        (25.6832, 7.053, None),
        (-262.511, 1.738, 1.72916),
        (50.6163, 0.15, None),
        (36.3305, 4.463, 1.84666),  # 5
        (128.9026, d6, None),
        (41.5099, 2.0, 1.48749),
        (34.7527, d8, None),
        (51.6592, 1.5, 1.84666),
        (21.5382, 6.318, 1.72916),  # 10
        (-102.5377, 0.15, None),
        (27.069, 4.857, 1.48749),
        (-255.0295, d13, None),
        (0.0, 1.745, None),
        (-579.1368, 3.469, 1.78472),  # 15
        (-19.8029, 1.5, 1.7859),
        (57.025, 1.158, None),
        (-88.3583, 1.485, 1.7859),
        (108.8552, d19, None),
        (68.6007, 3.679, 1.6968),  # 20
        (-42.3806, 0.15, None),
        (35.3336, 4.749, 1.55232),
        (-39.8426, 0.059, None),
        (-38.6416, 1.8, 1.8044),
        (32.1582, d25, None),  # 25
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
