"""US7085071B2/data-5: zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.8 to 4.23. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00181, 2.8024, 32.5, 1.49907, 8.73759, 5.63898, 3.4364, 1.30034),
    2: (8.69975, 3.3822, 18.8, 6.02482, 4.20686, 3.47797, 5.66793, 1.23043),
    3: (14.59999, 4.2297, 11.5, 9.3364, 0.90027, 1.00063, 8.50206, 0.87307),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.6571e-04, -3.5976e-06, 2.1295e-08),
    3: (0.0, -3.1013e-04, -8.1037e-08, -1.0469e-08),
    5: (0.0, 5.3799e-04, -4.0307e-06, -3.6862e-07),
    6: (0.0, -6.5914e-04, -1.9883e-06, -3.4368e-06),
    10: (0.0, -4.7066e-04, 4.5364e-06, -4.8564e-06),
    11: (0.0, -2.994e-04, 2.4034e-06, -4.5396e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.4438, 10.8003, (1.84666, 23.78)),  # 1
        (0.0, 0.15, None),
        (9.284, 2.8, (1.8061, 40.92)),
        (117.8804, d4, None),
        (-12.4847, 0.9, (1.8061, 40.92)),  # 5
        (4.8207, 0.7, None),
        (7.6884, 1.8, (1.7847, 26.29)),
        (-39.0595, d8, None),
        (0.0, d9, None),  # 9: stop
        (8.1567, 2.5, (1.7432, 49.34)),  # 10
        (-21.6861, 0.15, None),
        (5.7511, 1.9998, (1.58913, 61.14)),
        (0.0, 0.7, (1.84666, 23.78)),
        (3.5102, d14, None),
        (7.4387, 2.0, (1.618, 63.33)),  # 15
        (83.3687, d16, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
