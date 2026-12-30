"""Zoom lens, 18 elements, 24.8 to 67.9 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d26, d30, d32, d34
    1: (8.49315, 2.0, 23.054, 8.67, 2.76, 7.661, 3.109, 11.753954),
    2: (17.1233, 21.966, 7.122, 3.016, 2.196, 8.136, 10.012, 22.935327),
    3: (23.2534, 33.591, 2.0, 2.0, 2.542, 7.64, 12.574, 28.753434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.12101e-06, -1.77766e-09, 2.07046e-12, -3.82388e-16),
    20: (0.0, -1.59181e-05, -3.41748e-10, 5.2428e-11, -1.12143e-13),
    31: (0.0, -8.64573e-06, -1.8522e-08, 3.17657e-11, -2.40014e-13),
    33: (0.0, 1.15695e-06, 7.529e-10, -4.19329e-12, 4.10233e-15),
}  # fmt: skip


def rows(d5, d13, d19, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (11836.018, 2.5, 1.84666),  # 1
        (263.606, 3.519, 1.816),
        (996.8722, 0.2, None),
        (97.5302, 5.847, 1.816),
        (894.1609, d5, None),  # 5
        (469.8262, 2.0, 1.58887),
        (20.0932, 8.459, None),
        (-202.0263, 1.2, 1.7725),
        (46.2591, 0.2, None),
        (32.7348, 4.789, 1.7552),  # 10
        (757.6545, 3.868, None),
        (-30.1213, 1.2, 1.603),
        (-58.1128, d13, None),
        (0.0, 1.5, None),
        (43.9945, 3.971, 1.90265),  # 15
        (1479.766, 0.603, None),
        (33.0299, 7.156, 1.49782),
        (-34.0457, 1.3, 1.816),
        (92.8728, d19, None),
        (124.224, 4.029, 1.77387),  # 20
        (-37.2228, 0.2, None),
        (-64.0093, 1.2, 1.85478),
        (21.9014, 6.529, 1.59319),
        (-90.1349, 0.921, None),
        (48.318, 5.294, 1.834),  # 25
        (-66.0132, d26, None),
        (-1051.5067, 3.25, 1.94595),
        (-55.5153, 0.431, None),
        (-85.9904, 1.2, 1.6968),
        (23.6335, d30, None),  # 30
        (-49.1357, 1.3, 1.9515),
        (-2454.5649, d32, None),
        (121.4403, 4.78, 1.88202),
        (-126.7893, d34, None),  # 34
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
lens = build(table, epd=epd, angle=42.57)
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
