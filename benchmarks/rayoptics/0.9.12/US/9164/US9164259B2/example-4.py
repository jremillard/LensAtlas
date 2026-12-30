"""Zoom lens, 10 elements, 18 to 55.998 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d20
    1: (5.07042, 0.5, 15.182, 3.217, 8.094, 12.0, 1.000327),
    2: (7.9375, 9.118, 6.694, 4.878, 6.434, 20.404, 1.000204),
    3: (12.3073, 22.2, 1.933, 8.737, 2.575, 28.549, 0.997012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.99911e-05, -7.41608e-07, 1.28111e-08),
    11: (0.0, 5.3765e-05, -6.96376e-07, 1.63874e-08),
    15: (0.0, -8.91337e-05, -1.25301e-06, -1.27467e-08),
    16: (0.0, -8.99199e-05, -1.40522e-06, -8.90861e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (41.791, 2.2, 1.84666),  # 1
        (27.463, 6.97, 1.8042),
        (116.494, d3, None),
        (50.736, 1.2, 1.83481),
        (10.693, 8.256, None),  # 5
        (-40.325, 0.8, 1.48749),
        (14.459, 4.306, 1.90366),
        (48.408, d8, None),
        (0.0, 1.0, None),
        (11.911, 3.827, 1.58313),  # 10
        (-54.577, 1.766, None),
        (-214.156, 3.562, 1.834),
        (9.23, 3.897, 1.497),
        (-19.179, d14, None),
        (78.621, 1.224, 1.83441),  # 15
        (-1935.117, d16, None),
        (-21.758, 1.0, 1.497),
        (-43.189, d18, None),
        (0.0, 3.0, 1.5168),
        (0.0, d20, None),  # 20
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
lens = build(table, epd=epd, angle=38.27)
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
