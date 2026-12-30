"""Camera lens, 7 elements, 29.4 to 20.39 mm, f/3.56 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, object distance, d10, d12
    1: (8.25843, 1e10, 1.81, 16.41),
    2: (6.11511, 49.748, 6.87, 11.35),
    3: (4.03762, 20.073, 12.79, 5.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.01018e-05, -1.96853e-06, 2.65259e-08, -1.538e-10),
    2: (-1.512, 0.000111183, -2.30063e-06, 2.43499e-08, -9.7211e-11),
    9: (0.0, -4.27673e-05, -1.38786e-07, 3.67187e-09, -1.97732e-11),
    10: (0.0, 7.10611e-05, 7.09134e-08, -1.19545e-10, 1.25924e-11),
    11: (0.0, -3.8933e-05, 1.59672e-06, -2.82232e-08, 1.74647e-10),
    12: (0.0, -6.45827e-05, 1.3931e-06, -2.72708e-08, 1.69554e-10),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (120.643, 1.2, 1.58313),  # 1
        (13.015, 4.03, None),
        (20.388, 2.23, 1.68893),
        (-82.712, 2.45, None),
        (0.0, 9.0, None),  # 5
        (-8.842, 0.8, 1.76182),
        (-64.178, 3.77, 1.717),
        (-12.546, 0.24, None),
        (23.315, 4.96, 1.497),
        (-13.786, d10, None),  # 10
        (-89.3, 1.0, 1.53071),
        (14.544, d12, None),
        (36.796, 3.6, 1.90043),
        (304.583, 16.33, None),
        (0.0, 6.08, 1.51633),  # 15
        (0.0, 0.75, None),  # 16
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=20.78)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_2"] = focus(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
