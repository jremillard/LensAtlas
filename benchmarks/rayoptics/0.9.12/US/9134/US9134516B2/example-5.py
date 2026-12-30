"""Zoom lens, 12 elements, 6.81 to 12.12 mm, f/4 to 5.82. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d9, d21
    1: (1.7025, 17.61, 13.935303),
    2: (2.02838, 8.39, 17.533157),
    3: (2.08247, 2.5, 21.62364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.6202, 0.00017795, -8.50902e-07, 8.80151e-09, -4.92063e-11),
    4: (-9.6801, 0.000334768, -2.3145e-06, 2.38667e-08, -6.6272e-11),
    21: (-10.9668, 5.14793e-05, -1.99076e-07, 1.90083e-08, -3.13156e-10),
}  # fmt: skip


def rows(d9, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (25.4963, 1.6, 1.693501),  # 1
        (8.7016, 8.3378, None),
        (1761.2505, 1.0, 1.77377),
        (16.2941, 3.8243, None),
        (320.1643, 1.0, 1.49782),  # 5
        (15.1875, 2.5797, 1.834),
        (65.6207, 1.285, None),
        (17.596, 1.0216, 1.75692),
        (22.0706, d9, None),
        (34.9822, 3.0305, 1.58144),  # 10
        (-131.0907, 4.21, None),
        (0.0, 0.1, None),
        (10.5784, 2.0, 1.49782),
        (-25.3658, 0.8, 1.744),
        (24.7717, 1.795, None),  # 15
        (15.4535, 0.8, 1.719995),
        (8.7427, 6.6128, 1.49782),
        (-79.6252, 1.5, None),
        (31.6386, 4.0, 1.49782),
        (-8.8693, 1.0, 1.77377),  # 20
        (-31.4776, d21, None),  # 21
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
lens = build(table, epd=epd, angle=50.875)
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
