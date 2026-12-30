"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter, d8, d17, d21, d27, d29
    1: (4.12, 26.754, 2.0, 11.786, 5.019, 19.611088),
    2: (6.305, 7.684, 7.9, 5.887, 17.035, 20.201195),
    3: (8.4875, 0.5, 9.425, 4.361, 34.14, 18.089172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 9.52593e-06, -6.95106e-09, 1.8177e-12, 4.34677e-16),
    2: (-0.896, -2.28424e-05, 3.8522e-08, -4.02855e-11, 2.50646e-14),
    4: (0.0, 3.45313e-05, 2.43926e-08, -5.26585e-11, -1.44105e-14),
    9: (0.0, -3.39462e-06, -4.52751e-09, 0.0, 0.0),
    14: (0.0, -3.9954e-06, 6.90128e-09, -7.15162e-11, 2.30252e-13),
    24: (0.0, 2.95224e-06, 6.31531e-09, -6.95778e-11, 9.58472e-14),
    28: (0.0, 3.07452e-06, 6.73524e-10, 1.35472e-11, -3.33968e-14),
    29: (0.0, 7.09095e-06, -3.53806e-09, 1.19967e-11, -2.8878e-14),
}  # fmt: skip


def rows(d8, d17, d21, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (748.12416, 2.0, 1.8208),  # 1
        (24.27981, 6.249, None),
        (82.72688, 2.0, 1.90043),
        (29.19843, 11.941, None),
        (-38.35396, 2.0, 1.49782),  # 5
        (123.88139, 0.15, None),
        (58.33566, 5.662, 2.001),
        (-157.62198, d8, None),
        (53.58324, 6.922, 1.58313),
        (-22.47903, 1.5, 1.65454),  # 10
        (-43.3684, 0.15, None),
        (-111.21206, 1.5, 1.51742),
        (108.5298, 7.626, None),
        (45.76109, 1.5, 1.82227),
        (27.94575, 10.712, 1.48749),  # 15
        (-23.08227, 1.5, 1.68893),
        (-31.09319, d17, None),
        (0.0, 4.0, None),
        (-95.69123, 1.5, 1.744),
        (28.24642, 3.135, 1.80244),  # 20
        (114.16154, d21, None),
        (45.66871, 6.767, 1.49782),
        (-24.10121, 1.5, 1.88202),
        (-36.88706, 0.15, None),
        (51.43628, 1.5, 1.90043),  # 25
        (17.97428, 6.908, 1.49782),
        (53.78862, d27, None),
        (-135.0, 4.998, 1.7725),
        (-46.245, d29, None),  # 29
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
lens = build(table, epd=epd, angle=54.0)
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
