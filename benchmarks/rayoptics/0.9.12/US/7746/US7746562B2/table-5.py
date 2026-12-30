"""Zoom lens, 11 elements, 5.13 to 34.45 mm, f/3.51 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d21, d23
    1: (1.46154, 0.6, 8.66, 17.43, 1.0, 3.41),
    2: (2.34581, 4.99, 4.28, 9.72, 9.53, 2.59),
    3: (5.74167, 8.76, 0.5, 1.05, 18.19, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.20227e-05, -4.41726e-08, 2.02047e-08, -7.06606e-10),
    6: (0.0, 0.000121565, -1.36822e-07, 2.04976e-08, -6.73719e-10),
    7: (0.0, 0.000317622, -1.05265e-05, 2.20291e-07, -3.54143e-09),
    8: (0.0, -5.88966e-05, -7.49146e-06, -7.7001e-08, 0.0),
    12: (0.0, -0.000263292, 1.31949e-05, -1.72362e-06, 0.0),
    13: (0.0, 1.00751e-05, 1.54948e-05, -1.73639e-06, 0.0),
    15: (0.0, -0.000225513, 1.09723e-06, -7.0122e-08, 1.2122e-09),
    16: (0.0, 0.000231583, 1.27253e-06, -4.58123e-08, 1.24344e-09),
}  # fmt: skip


def rows(d6, d11, d14, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-48.541, 0.8, 2.00069),  # 1
        (16.832, 1.48, None),
        (0.0, 10.0, 1.90366),
        (0.0, 0.2, None),
        (18.089, 2.8, 1.72916),  # 5
        (-13.688, d6, None),
        (-15.666, 0.69, 1.83481),
        (10.42, 0.48, None),
        (22.849, 1.4, 1.92286),
        (-26.825, 0.7, 1.883),  # 10
        (28.091, d11, None),
        (7.984, 1.1, 1.62004),
        (12.841, 0.63, None),
        (0.0, d14, None),
        (8.39, 4.2, 1.497),  # 15
        (-12.715, 0.15, None),
        (20.858, 3.13, 1.7331),
        (-11.096, 0.64, 2.0033),
        (45.444, 2.03, None),
        (29.628, 1.0, 1.883),  # 20
        (5.905, d21, None),
        (9.485, 2.6, 1.497),
        (-67.288, d23, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 27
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
lens = build(table, epd=epd, angle=41.44)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.885)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.25)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
