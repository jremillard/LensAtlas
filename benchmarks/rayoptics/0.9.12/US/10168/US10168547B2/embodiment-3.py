"""Zoom lens, 28 elements, 103.02 to 339.518 mm, f/4.12 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # entrance pupil diameter, d6, d19, d27, d37, d39, d43, d45
    1: (25.0, 1.0, 16.5852, 4.781, 11.2758, 26.22, 11.7, 1.022696),
    2: (36.2184, 32.0, 9.0733, 5.7197, 8.8595, 17.1291, 29.7804, 0.973977),
    3: (52.3077, 61.9484, 1.8, 2.6664, 1.9998, 15.0002, 49.0957, 0.969071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    38: (0.0, 5.5304e-05, -8.74771e-07, 8.91726e-09, -4.7104e-11),
    39: (0.0, 6.02177e-05, -8.7679e-07, 9.24437e-09, -5.55747e-11),
}  # fmt: skip


def rows(d6, d19, d27, d37, d39, d43, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (111.5219, 2.2, 1.8061),  # 1
        (61.0274, 0.01, 1.56732),
        (61.0274, 5.1496, 1.59282),
        (172.2703, 0.2, None),
        (97.1005, 5.169, 1.497),  # 5
        (-935.1938, d6, None),
        (45.3396, 4.843, 1.80518),
        (-159.137, 0.01, 1.56732),
        (-159.137, 0.8, 1.62004),
        (54.0098, 15.1913, None),  # 10
        (-692.5256, 0.8, 1.84666),
        (26.1264, 0.01, 1.56732),
        (26.1264, 2.1451, 1.58144),
        (64.7698, 2.3176, None),
        (-50.9071, 1.3138, 1.80518),  # 15
        (-35.2186, 0.2, None),
        (-40.4345, 0.8, 1.7433),
        (110.8426, 1.5755, None),
        (0.0, d19, None),
        (41.851, 3.9858, 1.497),  # 20
        (-56.27, 0.2, None),
        (154.9743, 1.6804, 1.497),
        (-179.9708, 0.2, None),
        (115.3527, 3.7261, 1.54814),
        (-31.5119, 0.01, 1.56732),  # 25
        (-31.5119, 0.8, 1.90366),
        (-100.0427, d27, None),
        (-32.265, 0.8, 1.83481),
        (28.8492, 0.01, 1.56732),
        (28.8492, 3.887, 1.69895),  # 30
        (-73.1779, 11.4428, None),
        (518.4064, 4.0386, 1.51742),
        (-26.6781, 0.2, None),
        (50.7266, 4.4487, 1.51823),
        (-26.7657, 0.01, 1.56732),  # 35
        (-26.7657, 0.8, 1.90366),
        (-79.4442, d37, None),
        (89.2027, 0.8, 1.4971),
        (20.9138, d39, None),
        (-85.0173, 0.8, 1.8042),  # 40
        (22.2781, 0.01, 1.56732),
        (22.2781, 2.6562, 1.84666),
        (145.8321, d43, None),
        (0.0, 4.2, 1.5168),
        (0.0, d45, None),  # 45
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
lens = build(table, epd=epd, angle=5.8936)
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
