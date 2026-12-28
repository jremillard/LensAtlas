"""US11194137B2/data-3: zoom lens, 15 elements, 8.01 to 15.3 mm, f/3.78 to 4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d18, d28
    1: (8.01, 3.78, 88.65, 20.47, 4.8, 12.0),
    2: (15.3, 4.6, None, 3.08, 4.07, 28.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.69356e-06, -1.22814e-07, 1.34084e-09, -5.51465e-12),
    12: (0.0, -3.21536e-05, 2.7172e-07, -3.2472e-09, 9.35193e-12),
    24: (0.0, -3.17129e-06, 3.78703e-08, -1.62056e-10, 5.04675e-13),
}  # fmt: skip


def rows(d10, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.49, 2.0, (1.7725, 49.6)),  # 1
        (13.088, 13.22, None),
        (-87.448, 1.2, (1.76385, 48.5)),
        (56.343, 3.18, None),
        (-60.484, 1.2, (1.7725, 49.6)),  # 5
        (29.439, 0.15, None),
        (26.298, 6.32, (1.7876, 23.4)),
        (-33.786, 4.5, None),
        (-24.786, 1.0, (1.84666, 23.8)),
        (-50.968, d10, None),  # 10
        (0.0, 1.58, None),
        (23.084, 4.8, (1.58313, 59.4)),
        (-11.573, 0.7, (1.801, 35)),
        (-20.802, 0.15, None),
        (83.388, 1.8, (1.8044, 39.6)),  # 15
        (-25.168, 0.7, (1.90366, 31.3)),
        (-236.86, 1.06, None),
        (0.0, d18, None),  # 18: stop
        (31.814, 0.7, (1.83481, 42.7)),
        (17.928, 6.19, None),  # 20
        (-94.148, 0.7, (1.90366, 31.3)),
        (33.362, 4.0, (1.5927, 35.3)),
        (-53.356, 0.15, None),
        (28.697, 1.0, (1.854, 40.4)),
        (18.15, 6.92, (1.497, 81.5)),  # 25
        (-375.979, 0.15, None),
        (34.785, 4.58, (1.56732, 42.8)),
        (140.0, d28, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
