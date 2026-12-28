"""US12461348B2/example-6: zoom lens, 17 elements, 10.3 to 19.8 mm, f/2.89 to 4.12. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d14, d27, d29
    1: (10.3, 2.89, 61.76, 24.44, 2.17, 3.85, 2.01, 7.87, 1.19),
    2: (15.22, 3.5, 54.87, 9.22, 2.34, 4.2, 1.49, 7.76, 9.69),
    3: (19.8, 4.12, 47.54, 2.28, 2.1, 4.93, 1.0, 7.66, 17.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.92202e-08, -2.69648e-08, 6.09684e-11, -7.05373e-14, 4.15238e-17, -1.05285e-20),
    2: (-0.862038, 8.10669e-06, -3.15674e-08, -3.37489e-11, 3.31967e-13, -5.81678e-16, 3.32304e-19),
    22: (0.0, 2.2358e-05, -1.4342e-07, 1.13126e-09, -2.96786e-11, 1.87767e-13, 0.0),
    28: (0.0, 1.89068e-04, -1.82499e-06, 8.70129e-09, -5.29084e-11, 3.77732e-13, 0.0),
    29: (0.0, 1.81235e-04, -1.41031e-06, 3.38789e-09, 1.58728e-11, -5.28155e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d14, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.245, 2.0, (1.7645, 49.1)),  # 1
        (18.26, 13.76, None),
        (36.879, 1.0, (1.95375, 32.3)),
        (18.0, 10.79, None),
        (53.599, 1.0, (1.497, 81.5)),  # 5
        (21.569, 8.03, None),
        (-31.559, 0.8, (1.43875, 94.7)),
        (31.309, 4.96, (1.883, 40.8)),
        (-94.449, d9, None),
        (0.0, d10, None),  # 10: stop
        (53.95, 1.5, (1.66565, 35.6)),
        (-175.277, d12, None),
        (268.814, 0.8, (1.61772, 49.8)),
        (56.472, d14, None),
        (22.881, 0.5, (1.963, 24.1)),  # 15
        (10.376, 5.45, (1.90043, 37.4)),
        (94.514, 0.58, None),
        (-137.963, 0.5, (1.95375, 32.3)),
        (10.86, 3.42, (1.86966, 20)),
        (34.673, 0.1, None),  # 20
        (17.287, 5.79, (1.43875, 94.7)),
        (-61.411, 0.1, None),
        (16.219, 0.5, (2.0509, 26.9)),
        (11.08, 8.94, (1.43875, 94.7)),
        (-31.009, 0.5, None),  # 25
        (20.448, 1.0, (1.83481, 42.7)),
        (15.8, d27, None),
        (-15.305, 1.2, (1.854, 40.4)),
        (-22.734, d29, None),
        (-116.151, 6.84, (1.497, 81.5)),  # 30
        (-29.679, 11.35, None),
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
