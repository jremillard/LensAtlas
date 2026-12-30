"""Zoom lens, 11 elements, 4.7866 to 21.7424 mm, f/2.40244 to 4.84039. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d2, d8, d19, d21
    1: (1.99239, 0.2508, 22.1323, 2.6591, 3.881035),
    2: (3.16576, 3.0722, 7.7832, 6.3293, 5.016496),
    3: (4.49187, 5.8028, 0.5039, 16.6663, 5.178561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.81915, -0.000140483, 2.44424e-06, 2.91612e-08, -5.16642e-10),
    6: (0.0, -0.000207167, -2.33689e-06, 2.03945e-07, -3.22758e-09),
    11: (0.0, -0.0003449, -7.00104e-06, -2.70187e-06, 1.79925e-07),
}  # fmt: skip


def rows(d2, d8, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (43.07, 2.429, 1.86746),  # 1
        (-171.162, d2, None),
        (-145.351, 0.4, 1.79796),
        (11.487, 2.39, None),
        (78.378, 0.5, 1.69384),  # 5
        (8.104, 1.549, None),
        (10.908, 1.614, 1.99),
        (21.165, d8, None),
        (6.607, 1.729, 1.88312),
        (49.036, 0.15, None),  # 10
        (6.552, 1.622, 1.772),
        (-26.734, 0.008, 1.56732),
        (-26.734, 0.3, 1.91193),
        (4.004, 1.444, None),
        (0.0, 2.834, None),  # 15
        (-4.725, 0.4, 1.487),
        (-6.853, 0.1, None),
        (32.395, 1.115, 1.48778),
        (-9.163, d19, None),
        (10.764, 1.276, 1.59684),  # 20
        (37.041, d21, None),  # 21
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
lens = build(table, epd=epd, angle=41.025)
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
