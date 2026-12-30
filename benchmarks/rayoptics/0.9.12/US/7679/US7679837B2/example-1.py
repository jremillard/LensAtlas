"""Zoom lens, 15 elements, 4.801 to 115.032 mm, f/2.88 to 4.42. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d22, d25, d31
    1: (1.66701, 0.7, 24.421, 2.839, 2.2, 0.607314),
    2: (5.8602, 20.491, 3.905, 21.513, 11.4, 0.607325),
    3: (26.0136, 52.706, 2.0, 22.431, 2.736, 0.618883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.9599e-05, -2.0934e-07, 1.2905e-08, -1.9668e-10),
    16: (0.0, -4.372e-05, 2.4344e-07, -8.2591e-09, 1.7966e-10),
    21: (0.0, -0.0013146, -2.1307e-05, -2.4625e-07, 1.3891e-08),
    22: (0.0, -0.00094885, -1.8721e-05, 2.7312e-07, 9.7397e-09),
    26: (0.0, 0.00043938, 2.1699e-05, -2.1102e-06, 4.4565e-08),
    27: (0.0, 0.0014909, -3.2757e-05, -5.8581e-07, 1.7089e-08),
}  # fmt: skip


def rows(d5, d14, d22, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (90.885, 1.6, 1.883),  # 1
        (40.775, 6.145, 1.48749),
        (-339.265, 0.116, None),
        (40.149, 5.101, 1.497),
        (1012.77, d5, None),  # 5
        (44.169, 1.0, 1.92286),
        (10.644, 2.881, None),
        (31.886, 1.0, 1.81359),
        (15.317, 4.14, None),
        (-15.53, 0.958, 1.58913),  # 10
        (11.698, 3.933, 1.84666),
        (-20.461, 1.937, None),
        (-10.109, 0.8, 1.62041),
        (-44.781, d14, None),
        (0.0, 1.3, None),  # 15
        (8.871, 5.461, 1.58913),
        (-84.116, 0.1, None),
        (21.647, 3.855, 1.497),
        (-8.074, 1.724, 1.90366),
        (-96.076, 3.017, None),  # 20
        (21.691, 1.006, 1.53048),
        (16.669, d22, None),
        (24.33, 2.363, 1.5168),
        (-14.68, 1.0, 1.92286),
        (-20.026, d25, None),  # 25
        (-11.691, 3.24, 1.6028),
        (-13.135, 0.638, None),
        (0.0, 0.6, 1.5168),
        (0.0, 0.1, None),
        (0.0, 0.5, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
lens = build(table, epd=epd, angle=38.3945)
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
