"""Zoom lens, 12 elements, 18.5 to 53.3 mm, f/3.63 to 5.55. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (5.09642, 0.8, 4.20131, 11.16869, 22.791714),
    2: (7.02576, 8.47829, 2.95126, 6.36877, 28.258052),
    3: (9.6036, 14.74203, 4.23229, 0.8, 39.053651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-40.71, -9.89369e-09, -2.05283e-09, 1.18853e-11, -1.78987e-14),
    18: (3.8409, -0.000161115, 1.91543e-07, -6.86409e-08, 1.2338e-09),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.198, 0.8, 1.84666),  # 1
        (24.4358, 7.3655, 1.72916),
        (211.9356, d3, None),
        (82.8733, 0.8, 1.883),
        (10.8309, 6.4839, None),  # 5
        (-75.6483, 0.8, 1.788),
        (27.8532, 0.2, None),
        (19.3959, 3.8899, 1.84666),
        (-68.0805, d9, None),
        (-27.8595, 0.8, 1.806099),  # 10
        (-122.2398, d11, None),
        (12.8893, 3.0252, 1.741),
        (-32.29, 0.8, 1.846663),
        (422.4616, 0.8347, None),
        (0.0, 2.6582, None),  # 15
        (24.2267, 1.3307, 1.795),
        (72.2003, 1.3014, None),
        (56.1806, 2.7586, 1.741),
        (-8.2233, 0.8, 1.883),
        (23.9411, 1.7172, None),  # 20
        (-25.3892, 1.3324, 1.64769),
        (-17.5029, d22, None),  # 22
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
lens = build(table, epd=epd, angle=38.65)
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
