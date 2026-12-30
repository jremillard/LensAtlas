"""Zoom lens, 11 elements, 4.63 to 61.5 mm, f/3.47 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d22, d26
    1: (1.33429, 0.9356, 13.2196, 5.8446, 3.6761, 0.400178),
    2: (4.77099, 15.1545, 2.0216, 5.4441, 12.8974, 0.39981),
    3: (10.082, 21.806, 0.75, 20.5198, 2.5, 0.400043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.379, -0.000352091, -6.99485e-06, 0.0, 0.0),
    19: (0.0, 2.24029e-05, 2.12428e-06, -7.86881e-08, 1.91369e-09),
}  # fmt: skip


def rows(d5, d11, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (56.6215, 1.0246, 1.92286),  # 1
        (33.4397, 1.7903, 1.49782),
        (-103.5169, 0.1, None),
        (21.0388, 1.9979, 1.72916),
        (48.7444, d5, None),  # 5
        (-70.788, 0.7186, 1.883),
        (5.6866, 1.9, None),
        (-19.902, 0.6, 1.883),
        (15.1586, 0.4, None),
        (11.4098, 1.3583, 1.94595),  # 10
        (-490.2556, d11, None),
        (0.0, 0.45, None),
        (5.0795, 1.5309, 1.6779),
        (-204.9622, 0.7748, None),
        (9.6996, 0.6, 2.00069),  # 15
        (4.3732, 0.4373, None),
        (10.7905, 1.8182, 1.49782),
        (-28.9052, d18, None),
        (16.9034, 1.7715, 1.77377),
        (-32.1228, 0.2518, None),  # 20
        (-26.8909, 0.6, 1.84666),
        (182.544, d22, None),
        (0.0, 0.21, 1.51633),
        (0.0, 0.39, None),
        (0.0, 0.5, 1.51633),  # 25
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
lens = build(table, epd=epd, angle=42.3)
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
