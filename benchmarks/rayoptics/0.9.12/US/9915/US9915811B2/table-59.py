"""US9915811B2/table-59: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 44.8, 22.758, 4.9, 26.474, 65.854216),
    2: (35.0, 4.6, 38.8, 14.335, 8.723, 15.558, 74.567258),
    3: (43.87, 4.6, 32.4, 7.301, 12.368, 5.816, 87.306077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.715e-06, -1.463e-09, -5.046e-13, -3.263e-15),
    29: (0.0, -2.635e-06, 3.314e-10, -1.586e-13, 2.446e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.732, 2.06, (1.79952, 42.2)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.431, 7.59, None),
        (44.393, 1.65, (1.816, 46.6)),
        (25.367, 13.4, None),  # 5
        (-86.316, 2.0, (1.6779, 55.3)),
        (53.947, 4.95, None),
        (55.435, 7.13, (1.6398, 34.5)),
        (-149.495, d9, None),
        (83.857, 3.2, (1.6727, 32.1)),  # 10
        (327.659, 1.1, None),
        (69.229, 2.29, (1.80518, 25.4)),
        (28.168, 7.59, (1.58144, 40.7)),
        (-184.84, 5.27, None),
        (84.318, 3.78, (1.497, 81.6)),  # 15
        (-141.779, 1.71, None),
        (0.0, d17, None),  # 17: stop
        (-187.069, 1.5, (1.83481, 42.7)),
        (34.987, 4.61, (1.53172, 48.9)),
        (-76.198, 0.8, None),  # 20
        (-168.6, 1.5, (1.83481, 42.7)),
        (54.034, 0.97, None),
        (53.321, 2.43, (1.80518, 25.4)),
        (545.285, d24, None),
        (34.169, 5.59, (1.8, 29.9)),  # 25
        (0.0, 1.5, (1.801, 35)),
        (22.167, 11.18, (1.497, 81.6)),
        (-70.031, 0.75, None),
        (-3178.15, 0.3, (1.52972, 42.7)),
        (-3178.15, 2.61, (1.834, 37.2)),  # 30
        (31.757, 8.18, (1.497, 81.6)),
        (-76.901, d32, None),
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
