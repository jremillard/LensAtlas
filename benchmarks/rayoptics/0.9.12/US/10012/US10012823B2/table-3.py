"""Zoom lens, 8 elements, 2.4 to 11.85 mm, f/1.49 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # entrance pupil diameter, d2, d7, d15, d17
    1: (1.61074, 0.47, 14.78, 1.5, 2.62733),
    2: (3.79, 8.22, 4.25, 4.28, 2.62156),
    3: (4.74, 8.56, 1.13, 7.05, 2.63012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.000160374, -2.24295e-06, -3.44704e-08, 1.45425e-09, 0.0),
    2: (0.0, -0.000181935, -3.84578e-06, 9.03256e-08, 0.0, 0.0),
    9: (0.0, -0.00114243, -5.74163e-05, 5.55308e-06, -3.7731e-07, -3.43206e-09),
    10: (0.0, 0.00112743, -3.383e-05, 5.23239e-06, -3.2666e-07, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.887, 1.5, 1.55332),  # 1
        (48.829, d2, None),
        (80.64, 0.4, 1.90043),
        (5.862, 2.79, None),
        (-5.447, 0.4, 1.54814),  # 5
        (24.139, 0.8, 1.95906),
        (-25.441, d7, None),
        (0.0, -0.35, None),
        (4.435, 2.15, 1.55332),
        (-16.222, 0.15, None),  # 10
        (7.682, 0.85, 1.883),
        (11.58, 0.4, 1.80518),
        (3.452, 1.59, None),
        (5.862, 1.96, 1.437),
        (-7.769, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, d17, None),  # 17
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
lens = build(table, epd=epd, angle=43.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=12.1)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=7.7)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
