"""Zoom lens, 15 elements, 14.492 to 147.155 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d27
    1: (0.6, 3.037, 12.115, 8.5943, 13.897),
    2: (22.224, 2.538, 7.852, 1.2583, 32.832),
    3: (44.058, 6.54, 1.143, 0.7993, 44.981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3425.93, 2.18362e-05, -9.80298e-08, 3.60665e-10, 0.0),
    8: (-0.517, 3.70362e-05, 1.8391e-07, 7.64526e-10, 0.0),
    13: (0.0, 5.65472e-07, 0.0, 0.0, 0.0),
    17: (-7.988, 7.93184e-07, -1.85356e-06, 5.92816e-09, -4.61679e-11),
    18: (1411.903, -7.04577e-05, -2.03179e-06, 2.0823e-08, -1.45959e-10),
    22: (0.124, -1.31349e-05, -2.77725e-07, 2.08564e-08, -8.59325e-11),
    23: (-0.769, 7.81838e-05, 3.16953e-07, 2.67421e-09, 1.20019e-10),
}  # fmt: skip


def rows(d6, d12, d15, d16, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (73.9302, 2.1, 1.8),  # 1
        (40.9035, 0.3, None),
        (40.4114, 7.151, 1.497),
        (495.9819, 0.15, None),
        (50.1867, 4.8618, 1.618),  # 5
        (262.522, d6, None),
        (-698.1634, 1.2, 1.8061),
        (12.264, 5.49, None),
        (-45.3052, 0.9, 1.8061),
        (62.3258, 0.15, None),  # 10
        (22.5487, 3.8729, 1.80518),
        (-32.3052, d12, None),
        (-16.5286, 0.5943, 1.63387),
        (-13.3269, 0.5808, 1.6968),
        (-932.4168, d15, None),  # 15
        (0.0, d16, None),
        (24.941, 2.4958, 1.58913),
        (-365.2368, 0.15, None),
        (30.9852, 3.4724, 1.618),
        (-21.9888, 0.9, 1.90366),  # 20
        (433.4589, 2.5363, None),
        (24.3808, 8.3921, 1.497),
        (-25.6069, 5.38, None),
        (-31.637, 3.9973, 1.53172),
        (-14.8445, 1.2, 1.883),  # 25
        (-130.7616, 2.8597, 1.69895),
        (-72.2106, d27, None),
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
