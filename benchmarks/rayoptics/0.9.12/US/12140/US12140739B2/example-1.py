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
    1: (8.49315, 2.0, 18.977, 9.078, 2.614, 7.108, 3.198, 13.080984),
    2: (17.1233, 20.511, 5.779, 3.248, 2.197, 7.282, 9.812, 25.531918),
    3: (23.2534, 30.687, 2.0, 2.0, 2.001, 6.363, 13.117, 33.88656),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.79734e-06, -1.48626e-09, 2.33651e-12, -3.91747e-17),
    20: (0.0, -1.24053e-05, 2.41375e-10, 1.23614e-11, -2.66251e-14),
    26: (0.0, 1.94712e-06, -7.52657e-09, -2.53945e-12, 9.10643e-15),
    31: (0.0, -5.72467e-06, -2.8579e-08, 9.21679e-11, -4.86764e-13),
}  # fmt: skip


def rows(d5, d13, d19, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (11820.305, 2.5, 1.84666),  # 1
        (254.8436, 3.832, 1.59319),
        (1938.986, 0.2, None),
        (81.3609, 6.634, 1.816),
        (717.8392, d5, None),  # 5
        (170.2224, 2.0, 1.67798),
        (19.0228, 8.03, None),
        (-102.7918, 1.2, 1.59319),
        (39.9274, 0.2, None),
        (30.7705, 3.844, 1.85),  # 10
        (120.745, 4.556, None),
        (-26.699, 1.2, 1.603),
        (-48.194, d13, None),
        (0.0, 1.5, None),
        (51.8883, 3.971, 1.90265),  # 15
        (-335.1012, 0.2, None),
        (34.2757, 7.394, 1.49782),
        (-32.4829, 1.3, 1.816),
        (124.5969, d19, None),
        (73.3752, 4.605, 1.82098),  # 20
        (-40.9497, 0.222, None),
        (-60.6253, 1.2, 1.85478),
        (23.235, 6.747, 1.49782),
        (-68.9735, 0.93, None),
        (51.1526, 5.532, 1.80604),  # 25
        (-59.8674, d26, None),
        (364.3227, 3.545, 1.94595),
        (-58.9057, 0.2, None),
        (-87.4737, 1.2, 1.7725),
        (26.6831, d30, None),  # 30
        (-54.3769, 1.3, 1.9515),
        (226.2913, d32, None),
        (84.9939, 5.357, 1.83481),
        (-133.1562, d34, None),  # 34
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
