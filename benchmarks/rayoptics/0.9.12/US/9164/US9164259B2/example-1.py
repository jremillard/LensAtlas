"""Zoom lens, 10 elements, 18 to 56 mm, f/3.55 to 4.55. RayOptics 0.9.12.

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
    1: (5.07042, 0.5, 16.843, 3.261, 4.583, 12.0, 1.002852),
    2: (7.9375, 8.676, 6.938, 4.366, 3.478, 20.215, 1.004594),
    3: (12.3077, 25.427, 1.71, 5.824, 2.02, 27.024, 1.005354),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.91115e-05, -4.46317e-07, 9.77551e-09),
    11: (0.0, 7.87781e-05, -3.42308e-07, 8.79927e-09),
    15: (0.0, -0.00020668, -1.67531e-06, -2.34208e-08),
    16: (0.0, -8.32799e-05, -7.41376e-07, -1.02402e-08),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.92, 2.2, 1.84666),  # 1
        (31.86, 5.859, 1.72916),
        (128.093, d3, None),
        (70.71, 1.2, 1.834),
        (12.305, 9.331, None),  # 5
        (-57.304, 0.8, 1.56732),
        (15.475, 3.288, 1.84666),
        (113.257, d8, None),
        (0.0, 1.0, None),
        (11.255, 4.134, 1.58313),  # 10
        (-41.229, 0.998, None),
        (-76.032, 1.0, 1.70154),
        (7.695, 7.744, 1.497),
        (-17.959, d14, None),
        (-15.747, 3.259, 1.4971),  # 15
        (-11.32, d16, None),
        (-17.404, 1.0, 1.72916),
        (-181.898, d18, None),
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
