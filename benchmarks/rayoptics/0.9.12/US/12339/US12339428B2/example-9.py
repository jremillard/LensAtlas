"""Zoom lens, 19 elements, 24.7 to 194.001 mm, f/4.12 to 6.68. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d22, d27, d30, d34
    1: (6.00237, 1.5, 18.03389, 6.37316, 2.43986, 9.22531, 13.008901),
    2: (8.70277, 18.30775, 8.85777, 1.62225, 3.20131, 23.3038, 14.107211),
    3: (16.4874, 37.76411, 3.8496, 1.5, 6.09526, 13.81143, 36.192617),
    4: (29.0299, 54.05443, 1.5, 1.64117, 1.5, 17.88006, 49.06631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.29772e-06, -1.23182e-08, 7.32161e-11, -3.10876e-13),
    13: (0.0, -8.92953e-06, -3.71644e-08, 8.09196e-10, -5.73691e-12),
    15: (0.0, -1e-05, 2.2024e-08, -1.02146e-10, 0.0),
    20: (0.0, 3.32815e-06, 1.66254e-09, 0.0, 0.0),
    27: (0.0, 1e-05, -3.83755e-08, -1.30773e-10, -1.22891e-12),
}  # fmt: skip


def rows(d5, d13, d22, d27, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (215.1564, 1.5, 1.84666),  # 1
        (73.5337, 7.2326, 1.59319),
        (0.0, 0.1, None),
        (75.0074, 5.6048, 1.883),
        (344.8006, d5, None),  # 5
        (43.3708, 1.5, 1.883),
        (13.2343, 4.8088, None),
        (-47.4291, 1.5052, 1.883),
        (43.0037, 0.1, None),
        (28.6036, 4.0197, 1.92286),  # 10
        (-55.9891, 1.1418, None),
        (-23.0332, 1.5, 1.883),
        (-75.5957, d13, None),
        (0.0, 1.5, None),
        (28.4224, 4.3742, 1.598604),  # 15
        (-48.8993, 0.1504, None),
        (30.2173, 5.4129, 1.48749),
        (-31.584, 1.5, 1.903627),
        (-130.7132, 1.2693, None),
        (-107.8541, 1.5, 1.854203),  # 20
        (30.6579, 3.0466, 1.822542),
        (165.6444, d22, None),
        (33.3486, 1.5007, 1.883),
        (13.1929, 6.5567, 1.544771),
        (-190.2474, 0.7289, None),  # 25
        (37.5609, 4.7319, 1.574225),
        (-76.313, d27, None),
        (80.1779, 3.4856, 1.755201),
        (-127.8937, 1.5007, 1.740338),
        (26.5334, d30, None),  # 30
        (-26.2026, 1.5, 1.619799),
        (-54.6221, 0.1, None),
        (586.6701, 2.5595, 1.738351),
        (-391.8753, d34, None),  # 34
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
lens = build(table, epd=epd, angle=42.2718)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
