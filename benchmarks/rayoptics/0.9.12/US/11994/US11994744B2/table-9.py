"""Telephoto lens, 7 elements, 46.5 mm, f/3.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 13.5209

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-1.926415, -0.0003458809, 6.839703e-05, -5.89742e-06, 3.367439e-07, -1.478965e-08, 4.693708e-10, -9.546222e-12, 1.086785e-13, -5.229203e-16),
    5: (0.0, -0.001365129, 0.000398286, -3.887428e-05, 2.034126e-06, -6.374928e-08, 1.253787e-09, -1.56592e-11, 1.205625e-13, -4.675532e-16),
    6: (0.0, 0.003048769, -5.601346e-05, 9.025745e-06, -2.154679e-06, 2.11775e-07, -1.062136e-08, 2.944032e-10, -4.316113e-12, 2.630149e-14),
    7: (0.0, 0.003215854, -0.0008654884, 0.0001322561, -1.323203e-05, 8.662546e-07, -3.650093e-08, 9.498587e-10, -1.385081e-11, 8.640705e-14),
    8: (0.0, -0.001389071, 1.797932e-05, 2.224101e-05, -4.829092e-06, 4.434618e-07, -2.232732e-08, 6.436439e-10, -9.988304e-12, 6.490409e-14),
    9: (0.0, -0.003836079, 0.0007010265, -6.567979e-05, 2.103576e-06, 1.156794e-07, -1.364344e-08, 5.403891e-10, -1.004054e-11, 7.306798e-14),
    10: (0.0, -0.00236374, 0.0006570948, -8.000873e-05, 7.189335e-06, -4.582154e-07, 1.889576e-08, -4.640596e-10, 6.08989e-12, -3.270233e-14),
    11: (0.0, 0.0002304568, 0.0002044147, -5.660216e-05, 7.24139e-06, -5.320699e-07, 2.376956e-08, -6.374257e-10, 9.420963e-12, -5.892389e-14),
    12: (0.0, 0.0002771085, 4.101756e-05, -2.521864e-05, 4.222455e-06, -3.088618e-07, 1.25496e-08, -3.080387e-10, 4.442056e-12, -2.939438e-14),
    13: (0.0, 0.0005114974, -2.003331e-05, 6.734665e-06, 1.717765e-07, -4.363404e-08, 2.101975e-09, -5.576495e-11, 1.014623e-12, -9.68558e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.0, 1.519),  # 1
    (0.0, 8.0, 1.519),
    (0.0, 11.0, None),
    (13.49, 4.25, 1.537),
    (-13.0, 1.439, None),  # 5
    (-6.29, 0.6, 1.621),
    (-80.4985, 0.546, None),
    (36.0447, 2.486, 1.68),
    (-21.7129, 0.918, None),
    (-6.53, 1.185, 1.642),  # 10
    (-9.96, 0.025, None),
    (-12.0, 0.702, 1.571),
    (-11.9, 1.02, None),
    (0.0, 0.11, 1.519),
    (0.0, 32.901, None),  # 15
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=4.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
