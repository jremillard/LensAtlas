"""Zoom lens, 5 elements, 6.168 to 17.098 mm, f/3.44 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.79042, 6.347, 2.177, 0.402),
    2: (2.0383, 3.585, 0.464, 4.877),
    3: (2.40817, 0.5, 1.29, 7.136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00111541, -2.66328e-05, -3.54198e-05, 1.02073e-06),
    4: (0.0, 0.0027486, 7.8174e-05, 2.08549e-05, -2.0603e-06),
    5: (0.0, 0.00628485, 0.000645849, -2.30859e-05, -6.12957e-06),
    6: (0.0, 0.0108449, 0.00200891, -0.000316085, 0.000137724),
    10: (0.0, -0.0144376, 0.00172192, -0.000216804, -5.15958e-06),
    11: (0.0, -0.0162581, 0.00157776, -0.000185613, 8.87265e-08),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-9.0972, 0.6, 1.497),  # 1
        (14.4432, d2, None),
        (2.9945, 1.7574, 1.58913),
        (-10.6544, 0.3, None),
        (-9.2565, 0.978, 1.82184),  # 5
        (-152.3293, 0.8373, None),
        (0.0, d7, None),
        (14.3523, 0.6, 1.48749),
        (4.0966, 1.45, None),
        (6.2843, 0.6, 1.607),  # 10
        (6.9666, d11, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=31.068)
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
