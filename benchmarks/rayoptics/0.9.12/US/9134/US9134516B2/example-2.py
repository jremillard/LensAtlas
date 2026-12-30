"""Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d7, d19
    1: (1.91667, 17.66, 13.751871),
    2: (2.11111, 8.41, 17.866967),
    3: (2.17241, 2.5, 22.672099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.4266, 0.000140036, -4.94433e-07, 6.7078e-09, -4.23849e-11),
    4: (-8.0504, 0.000333815, -2.30596e-06, 2.32236e-08, -4.68219e-11),
    17: (-189.4, -7.11673e-05, 7.32974e-07, -4.46117e-08, 7.00463e-10),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.0, 1.6, 1.693501),  # 1
        (8.6657, 8.5, None),
        (200.0, 1.0, 1.77377),
        (15.4086, 5.3617, None),
        (50.2686, 1.0, 1.49782),  # 5
        (12.9745, 3.1234, 1.834),
        (48.8592, d7, None),
        (10.7432, 1.2, 1.58144),
        (18.1159, 4.18, None),
        (0.0, 1.0, None),  # 10
        (19.2017, 2.0, 1.49782),
        (-12.7503, 0.8, 1.744),
        (-115.2978, 1.5, None),
        (17.2461, 2.3597, 1.49782),
        (-9.1207, 0.8, 1.719995),  # 15
        (-32.7902, 5.2972, None),
        (80.8914, 1.0, 1.77377),
        (11.5205, 4.0, 1.49782),
        (-26.9694, d19, None),  # 19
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
lens = build(table, epd=epd, angle=50.15)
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
