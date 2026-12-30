"""Zoom lens, 17 elements, 18.5401 to 174.6008 mm, f/3.60548 to 5.7687. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d21, d28, d30
    1: (5.1422, 1.96, 38.7428, 1.8976, 3.1819, 28.2368, 16.133577),
    2: (11.5093, 20.6467, 11.2656, 10.6881, 18.5741, 12.8447, 16.132918),
    3: (30.2669, 40.1005, 1.0, 1.5, 16.4332, 14.9856, 16.12856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.10416e-05, -2.9286e-08, -6.98171e-10, 4.08074e-12, 1.7374e-24, -2.70044e-28),
    13: (0.0, -9.93011e-06, 5.89524e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.13075e-05, 1.02487e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -1.01537e-05, 1.79066e-08, -3.49077e-10, 4.2714e-12, 0.0, 0.0),
    27: (0.0, 4.25046e-05, 2.21671e-08, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.79639e-05, 1.43785e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 3.72666e-06, -3.41007e-09, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 2.7145e-05, -4.0567e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (80.3766, 1.5, 1.84666),  # 1
        (51.5659, 8.131, 1.497),
        (-256.3699, 0.15, None),
        (46.5087, 4.7622, 1.618),
        (146.3507, d5, None),  # 5
        (-64.7718, 0.1984, 1.5134),
        (-66.8729, 1.05, 1.883),
        (15.0289, 3.8129, None),
        (-27.5151, 0.8, 1.72916),
        (53.095, 0.15, None),  # 10
        (32.1292, 2.2332, 1.94595),
        (-264.573, d12, None),
        (17.0648, 4.1381, 1.68893),
        (-188.8195, 1.5971, None),
        (94.7672, 0.8, 1.85014),  # 15
        (11.65, 4.4558, 1.497),
        (-175.5436, d17, None),
        (0.0, 3.5, None),
        (30.6165, 3.3145, 1.55332),
        (-22.2505, 0.6, 1.80518),  # 20
        (-35.7007, d21, None),
        (21.0017, 0.6, 1.83481),
        (11.4149, 2.3678, None),
        (-17.6, 0.6, 1.8042),
        (70.6621, 2.0669, 1.78472),  # 25
        (-59.2691, 0.15, None),
        (32.1103, 2.7451, 1.5311),
        (-66.8568, d28, None),
        (20.5977, 4.6937, 1.5067),
        (97.0676, d30, None),  # 30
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
lens = build(table, epd=epd, angle=33.4645)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.7654)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.4972)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
