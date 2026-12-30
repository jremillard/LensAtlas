"""Zoom lens, 9 elements, 7.00943 to 35.00249 mm, f/2.84 to 3.8784. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d9, d14, d16
    1: (2.46811, 0.65, 17.19034, 0.8, 7.65597, 2.12115),
    2: (5.30303, 8.83784, 6.04002, 0.79787, 6.424, 5.35351),
    3: (9.02498, 14.65673, 1.50167, 0.79787, 15.77566, 4.13256),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-0.1059, 3.46e-07, 4.6678e-09),
    6: (-0.6957, -0.00012458, 3.0542e-06),
    7: (-0.7528, -0.00043041, 2.1935e-05),
    8: (-0.969, -0.00013472, 7.2254e-06),
    10: (3.7659, -0.00038282, 1.5704e-05),
    11: (-0.9658, -0.00022045, 1.4126e-05),
    15: (-0.9236, 3.1124e-05, 2.9451e-07),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (26.445, 0.8, 1.84666),  # 1
        (13.8156, 2.7, 1.73077),
        (-192.7244, d3, None),
        (43.7694, 0.7, 1.6968),
        (10.8906, 2.2, None),  # 5
        (-15.3637, 1.0, 1.63494),
        (-6.7944, 0.9, 1.7432),
        (-208.001, d8, None),
        (0.0, d9, None),
        (24.1688, 1.8, 1.7425),  # 10
        (-19.2188, 0.15, None),
        (5.4497, 2.7, 1.6968),
        (13.4248, 0.6, 1.84666),
        (4.2048, d14, None),
        (10.9456, 2.0, 1.58313),  # 15
        (-35.4704, d16, None),
        (0.0, 0.758, 1.54771),
        (0.0, 0.4787, None),
        (0.0, 0.3989, 1.51633),
        (0.0, 1.3603, None),  # 20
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
lens = build(table, epd=epd, angle=30.3)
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
