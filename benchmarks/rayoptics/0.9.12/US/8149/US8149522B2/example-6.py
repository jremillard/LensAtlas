"""Zoom lens, 12 elements, 5.03259 to 48.55784 mm, f/3.2977 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # entrance pupil diameter, d4, d10, d17, d19
    1: (1.52609, 0.3, 15.14897, 2.13488, 4.837),
    2: (3.01415, 9.31988, 8.05782, 11.83358, 3.67982),
    3: (8.09297, 18.90484, 1.55825, 15.38651, 2.92755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.0013, 7.316e-05, -3.1268e-07, 4.3765e-10, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 2.09e-05, -1.7863e-08, -5.6099e-10, 7.6797e-12, -3.7611e-14, 0.0, 0.0),
    5: (0.0, -0.00013615, -6.3938e-07, 3.2295e-08, -2.3838e-10, 0.0, 0.0, 0.0),
    6: (0.0, 3.142e-05, -1.2555e-06, 2.1634e-07, -1.6669e-08, 0.0, 0.0, 0.0),
    9: (0.0, 0.00016099, 6.6511e-07, -8.3282e-07, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -0.00031397, -5.8089e-06, 9.229e-08, 4.2491e-09, -8.0611e-11, 0.0, 0.0),
    12: (0.0, -0.00035442, 0.00023445, -8.4573e-05, 1.6226e-05, -1.0479e-06, 0.0, 0.0),
    13: (0.0, 0.001402, 0.00044211, -0.00018311, 4.3797e-05, -3.5031e-06, 0.0, 0.0),
    18: (0.0, -7.7606e-05, 1.4857e-06, 0.0, 0.0, 2.827e-10, 0.0, 0.0),
    19: (0.0, 0.0, 0.0, 0.0, 5.4079e-09, 0.0, 0.0, 2.1592e-13),
}  # fmt: skip


def rows(d4, d10, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (31.9706, 4.0, 1.72916),  # 1
        (-30.387, 0.2, 1.5254),
        (-27.9298, 0.1, 1.63387),
        (-202.4159, d4, None),
        (109.3838, 0.8, 1.85135),  # 5
        (6.617, 2.7747, None),
        (-83.1273, 1.7176, 1.94595),
        (-12.8051, 0.5, 1.63419),
        (-13.296, 0.7, 1.7432),
        (55.923, d10, None),  # 10
        (0.0, 0.0, None),
        (4.5726, 2.4175, 1.59201),
        (-34.9432, 0.101, None),
        (8.0854, 1.4746, 1.497),
        (-15.6925, 0.2, 1.63419),  # 15
        (-21.1249, 0.42, 1.62004),
        (3.4226, d17, None),
        (21.8659, 2.3087, 1.53071),
        (-12.8969, d19, None),
        (0.0, 0.4, 1.51633),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.1875, None),  # 23
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
