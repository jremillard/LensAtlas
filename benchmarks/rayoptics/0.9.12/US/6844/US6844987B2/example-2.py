"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (6.6, 7.124194),
    2: (3.28, 17.157377),
    3: (0.96, 30.910483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.039066, -9.5646e-05, 1.5509e-06, -1.5594e-07, 7.3644e-09, -6.1448e-11),
    4: (0.17216, 0.00018438, 9.4879e-07, 8.725e-08, 2.0481e-09, -1.7934e-10),
    8: (1.3154, 3.3742e-05, 2.0678e-06, -2.4351e-08, 5.8359e-10, -7.2627e-12),
    9: (-0.446772, -7.2355e-05, 1.0601e-06, -3.8547e-08, 8.4289e-10, -8.7627e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-27.804, 0.9, 1.744),  # 1
        (12.361, 0.15, None),
        (10.724, 3.0, 1.6935),
        (-28.95, 3.3, None),
        (-169.616, 1.0, 1.84666),  # 5
        (17.154, 3.6, 1.72342),
        (-11.383, d7, None),
        (-40.544, 3.1, 1.5247),
        (-23.972, 4.15, None),
        (-8.928, 1.3, 1.8042),  # 10
        (-41.797, d11, None),  # 11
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
