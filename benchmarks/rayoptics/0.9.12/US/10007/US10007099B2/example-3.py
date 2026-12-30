"""Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.6 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d24, d26
    1: (3.96111, 2.301, 26.501, 2.392, 3.53, 13.5, 1.116676),
    2: (7.516, 13.711, 8.831, 3.802, 8.133, 17.703, 1.16911),
    3: (18.0091, 30.225, 2.045, 14.447, 2.0, 13.5, 0.938915),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.6992e-05, 1.5202e-07, 1.0224e-08),
    14: (0.0, 9.3824e-05, 3.0875e-07, 1.2966e-08),
    18: (0.0, -0.0001094, -6.1173e-07, 0.0),
    19: (0.0, -0.00010586, -4.3117e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (55.637, 1.2, 1.8467),  # 1
        (35.997, 5.169, 1.497),
        (688.516, 0.1, None),
        (41.08, 4.006, 1.6968),
        (195.32, d5, None),  # 5
        (-454.535, 0.8, 1.9108),
        (10.583, 4.625, None),
        (-30.504, 0.8, 1.881),
        (29.951, 0.1, None),
        (22.006, 2.919, 1.9229),  # 10
        (-61.375, d11, None),
        (0.0, 0.1, None),
        (15.66, 4.639, 1.7308),
        (-48.995, 2.624, None),
        (-48.941, 0.8, 1.9037),  # 15
        (12.525, 7.782, 1.497),
        (-12.999, d17, None),
        (-940.006, 4.2, 1.5831),
        (-36.781, d19, None),
        (-54.041, 0.8, 1.883),  # 20
        (22.058, 1.0, 1.497),
        (23.898, 1.948, None),
        (29.826, 2.894, 1.6541),
        (-131.437, d24, None),
        (0.0, 4.2, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
lens = build(table, epd=epd, angle=37.185)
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
