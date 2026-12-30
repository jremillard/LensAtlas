"""Zoom lens, 19 elements, 24.726 to 85.004 mm, f/3.65 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d27, d30, d34
    1: (6.77349, 1.5, 13.72037, 8.9515, 1.97894, 10.03133, 11.706871),
    2: (12.5013, 24.03902, 5.30562, 2.76337, 1.51459, 16.6838, 19.349193),
    3: (18.8887, 40.38368, 1.5, 0.3, 1.15589, 19.50588, 30.040478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 6.15332e-05, -2.11407e-07, 7.47121e-10, -1.12141e-12),
    30: (0.0, -1.68999e-05, 1.65258e-07, -4.68439e-10, 7.74341e-13),
}  # fmt: skip


def rows(d5, d13, d21, d27, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (200.0, 2.0, 1.84666),  # 1
        (112.4996, 4.3442, 1.48749),
        (642.3642, 0.1, None),
        (64.3082, 6.0839, 1.48749),
        (1033.4518, d5, None),  # 5
        (91.5822, 1.2, 1.816),
        (16.7434, 5.0969, None),
        (-135.4549, 1.1, 1.670176),
        (31.8729, 0.1, None),
        (24.8799, 4.1715, 1.84666),  # 10
        (-336.6794, 1.4309, None),
        (-32.2164, 1.0, 1.816),
        (-277.8484, d13, None),
        (0.0, 2.0, None),
        (41.4933, 2.7587, 1.8485),  # 15
        (-1372.9949, 0.5, None),
        (55.1173, 0.9, 1.847939),
        (24.3945, 4.0805, 1.586546),
        (-76.2325, 1.8582, None),
        (-25.5665, 1.0, 1.847872),  # 20
        (-37.7016, d21, None),
        (46.4011, 6.1027, 1.816),
        (-43.4919, 1.0, 1.847083),
        (397.5382, 0.1, None),
        (28.7499, 1.1, 1.85026),  # 25
        (18.0, 11.1086, 1.48749),
        (-25.6478, d27, None),
        (-713.8966, 3.6653, 1.84666),
        (-42.0, 1.0, 1.796882),
        (31.7158, d30, None),  # 30
        (-19.7135, 1.4, 1.536206),
        (-42.7591, 0.1, None),
        (217.194, 3.3164, 1.68376),
        (-160.0, d34, None),  # 34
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
lens = build(table, epd=epd, angle=43.5247)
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
