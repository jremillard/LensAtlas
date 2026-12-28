"""US12360349B2/example-1: zoom lens, 14 elements, 9.27 to 17.46 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22, d24
    1: (9.27, 4.12, 63.98, 20.01, 2.69, 3.08, 15.71),
    2: (13.03, 4.12, 56.92, 8.87, 2.84, 4.43, 19.67),
    3: (17.46, 4.12, 51.1, 1.45, 2.59, 6.79, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.33902e-05, 2.91057e-08, -1.28735e-10, 2.51334e-13, -2.33449e-16, 9.78493e-20),
    2: (-2.18793, 1.80881e-05, 7.96064e-08, 1.06798e-10, -1.71074e-12, 5.08897e-15, -4.61662e-18),
    23: (0.0, -5.76115e-05, 1.78402e-08, -1.18082e-09, -3.50838e-12, 8.05514e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.063, 2.9, (1.804, 46.6)),  # 1
        (26.089, 5.22, None),
        (30.802, 1.4, (2.001, 29.1)),
        (15.833, 7.94, None),
        (74.154, 1.3, (1.72916, 54.7)),  # 5
        (17.697, 5.96, None),
        (-50.904, 1.3, (1.497, 81.5)),
        (19.613, 0.2, None),
        (19.629, 6.63, (1.64769, 33.8)),
        (-52.032, d10, None),  # 10
        (0.0, 1.27, None),  # 11: stop
        (15.207, 1.0, (1.98612, 16.5)),
        (11.273, 6.7, (1.51742, 52.4)),
        (-17.526, 1.0, (1.90043, 37.4)),
        (16.259, 4.01, (1.8081, 22.8)),  # 15
        (-35.635, d16, None),
        (14.359, 1.2, (2.0509, 26.9)),
        (10.914, 7.82, (1.497, 81.5)),
        (-56.745, 0.15, None),
        (20.172, 1.2, (1.95375, 32.3)),  # 20
        (10.293, 8.27, (1.43875, 94.7)),
        (216.278, d22, None),
        (-44.874, 1.5, (2.001, 29.1)),
        (-241.108, d24, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
