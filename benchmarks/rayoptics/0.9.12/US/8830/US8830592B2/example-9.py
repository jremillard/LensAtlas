"""Zoom lens, 14 elements, 16.48 to 31.01 mm, f/4.32 to 5.86. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d9, d25
    1: (3.81481, 22.83854, 38.297299),
    2: (4.80154, 7.47382, 52.964565),
    3: (5.29181, 1.5726, 63.564733),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (16.6085, 1.79431e-06, 6.80079e-10, -1.86415e-13, -8.67549e-16, 1.6129e-18),
    2: (-1.2161, -7.04903e-06, -1.23127e-08, -1.85973e-11, -5.29912e-14, 2.795e-16),
    4: (-1.0, 2.47716e-05, 2.95962e-08, -1.5856e-13, -1.5856e-13, -2.042e-15),
}  # fmt: skip


def rows(d9, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (143.1913, 3.0, 1.74443),  # 1
        (15.6782, 11.0, None),
        (410.4013, 3.0, 1.713),
        (206.9456, 4.5, None),
        (-89.1834, 2.0, 1.816),  # 5
        (15.1616, 7.5, 1.60342),
        (40.8243, 0.1, None),
        (26.8914, 5.5, 1.71736),
        (-157.9244, d9, None),
        (46.8881, 1.0, 1.804),  # 10
        (16.8336, 2.5, 1.5168),
        (141.4373, 0.1, None),
        (25.7582, 2.5, 1.49782),
        (353.5585, 6.0, None),
        (0.0, 0.7, None),  # 15
        (29.4255, 2.5, 1.49782),
        (-63.3534, 4.6, None),
        (-51.5779, 8.0, 1.744),
        (-65.0596, 2.0, None),
        (-78.0641, 1.0, 1.755),  # 20
        (17.778, 5.0, 1.51823),
        (-21.404, 0.1, None),
        (-67.906, 5.5, 1.49782),
        (-12.6974, 1.0, 1.83481),
        (-31.7192, d25, None),  # 25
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
lens = build(table, epd=epd, angle=53.87)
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
