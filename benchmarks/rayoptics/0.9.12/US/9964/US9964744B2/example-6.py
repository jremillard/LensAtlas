"""Zoom lens, 12 elements, 14.313 to 97.932 mm, f/3.84 to 6.3. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d19, d21, d23
    1: (3.72929, 0.823, 15.925, 1.183, 4.076, 14.204381),
    2: (6.54108, 11.615, 7.41, 3.377, 13.318, 14.212983),
    3: (15.5423, 27.8, 0.5, 5.99, 17.716, 14.222382),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00025279, 9.4267e-06, -1.9601e-07, 1.8863e-09, 0.0),
    9: (0.0, -0.00021399, 9.9858e-06, -2.1128e-07, 2.1334e-09, 0.0),
    12: (0.0, -4.4397e-05, -1.8044e-07, -6.5472e-09, -7.211e-10, -2.6395e-12),
    13: (0.0, -0.00024019, 1.5737e-06, -7.9213e-08, 1.6915e-09, -3.5985e-11),
    18: (0.0, -0.00031055, 1.5189e-06, -8.948e-08, 0.0, 0.0),
    19: (0.0, 0.00047466, 1.4171e-06, 2.4253e-07, 0.0, 0.0),
    20: (0.0, -7.001e-05, -1.5371e-05, 3.7198e-07, -1.5069e-09, 0.0),
    21: (0.0, -4.7854e-05, -1.7502e-05, 2.5789e-07, 8.973e-11, 0.0),
    22: (0.0, 7.8257e-06, 5.4763e-07, -6.39e-10, -1.6289e-11, 0.0),
    23: (0.0, 8.3895e-06, 9.8844e-08, 5.5073e-09, -3.3714e-11, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (50.565, 1.1, 1.84666),  # 1
        (35.029, 4.737, 1.603),
        (124.412, 0.117, None),
        (38.826, 4.135, 1.59282),
        (148.038, d5, None),  # 5
        (137.051, 0.7, 1.883),
        (10.136, 3.005, None),
        (-20.381, 0.7, 1.72903),
        (88.392, 0.1, None),
        (20.302, 1.8, 1.94595),  # 10
        (74.404, d11, None),
        (9.017, 3.288, 1.58313),
        (51.953, 0.493, None),
        (0.0, 0.2, None),
        (11.237, 3.253, 1.497),  # 15
        (-14.346, 0.5, 1.90366),
        (26.641, 0.143, None),
        (10.827, 1.8, 1.73077),
        (39.424, d19, None),
        (-238.855, 0.685, 1.53071),  # 20
        (9.768, d21, None),
        (-63.044, 4.68, 1.53071),
        (-16.643, d23, None),  # 23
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
lens = build(table, epd=epd, angle=41.35)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
