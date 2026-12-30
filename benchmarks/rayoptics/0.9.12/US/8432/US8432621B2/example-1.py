"""Zoom lens, 15 elements, 14.332 to 146.459 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 3.213, 12.313, 5.9791, 5.036, 12.74),
    2: (21.258, 3.013, 6.895, 0.9701, 2.189, 34.025),
    3: (44.066, 5.931, 1.174, 0.7991, 1.494, 45.699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3235.153, 1.84275e-05, -1.54575e-07, 5.69972e-10, 0.0),
    8: (-0.635, 3.66362e-05, 3.64581e-08, -1.24416e-09, 0.0),
    13: (0.0, 3.93878e-06, 0.0, 0.0, 0.0),
    17: (-0.916, 4.59734e-06, -3.83798e-07, 8.50881e-09, -1.29452e-10),
    18: (-9.237, 1.13787e-05, -3.88271e-07, 8.80566e-09, -1.34973e-10),
    22: (3.131, -3.46075e-06, 2.00582e-07, 1.72429e-09, -1.34137e-11),
    23: (-0.832, 9.49678e-05, 4.91843e-07, 1.8106e-09, 5.03223e-11),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (74.6204, 2.1, 1.8),  # 1
        (41.7491, 0.3, None),
        (41.5162, 6.6415, 1.497),
        (357.858, 0.15, None),
        (48.9188, 4.9283, 1.618),  # 5
        (288.911, d6, None),
        (-687.6047, 1.2, 1.8061),
        (13.978, 5.49, None),
        (-38.2514, 0.9, 1.8061),
        (50.487, 0.15, None),  # 10
        (25.2338, 3.4509, 1.80518),
        (-34.3682, d12, None),
        (-16.9874, 0.9108, 1.63387),
        (-11.6414, 0.864, 1.6968),
        (-1425.5553, d15, None),  # 15
        (0.0, d16, None),
        (24.0151, 2.5198, 1.58913),
        (-327.8187, 0.15, None),
        (29.8587, 4.0523, 1.618),
        (-22.7427, 0.9, 1.90366),  # 20
        (422.9147, d21, None),
        (23.8537, 9.0733, 1.497),
        (-25.9203, 5.38, None),
        (-34.4275, 3.7999, 1.53172),
        (-15.9013, 1.2, 1.883),  # 25
        (-144.2313, 2.9352, 1.69895),
        (-81.4366, d27, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.745, None),  # 29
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
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
