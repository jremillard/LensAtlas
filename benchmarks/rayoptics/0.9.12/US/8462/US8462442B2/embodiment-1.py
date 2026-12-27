"""US8462442B2/embodiment-1: zoom lens, 8 elements, 5.143 to 24.269 mm, f/3.29 to 5.65. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1431, 3.29015, 39.7157, 0.5, 14.3643, 1.95, 5.4231, 0.506064),
    2: (11.1843, 4.01644, None, 7.4045, 5.4342, 5.084, 5.862, 0.489956),
    3: (24.2692, 5.64694, None, 13.6271, 1.45, 13.7078, 2.4927, 0.491864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.4658e-06, 9.24959e-08, -1.94161e-09, 1.28468e-11),
    4: (0.0, 1.90757e-04, -2.48139e-06, 2.09358e-08, -1.46592e-10),
    5: (-3.89389, 2.6095e-03, -6.64984e-05, 1.90753e-06, -2.68626e-08),
    9: (-0.322756, -2.20274e-04, 5.00961e-06, -3.55501e-07, 2.49143e-07),
    14: (0.0, -1.11027e-04, 2.59208e-05, -1.40393e-06, 3.02037e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.88697, 0.7, (2.14422, 17.5)),  # 1
        (33.61269, 2.7, (1.883, 40.8)),
        (-78.62344, d3, None),
        (-29.6144, 0.9, (1.85976, 40.6)),
        (5.38671, 0.9697, None),  # 5
        (7.60867, 1.7, (2.0017, 20.6)),
        (17.83321, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.83218, 2.5, (1.85976, 40.6)),
        (-20.78204, 0.4, (1.84666, 23.8)),  # 10
        (4.18088, 0.6, None),
        (23.22285, 1.7, (1.883, 40.8)),
        (-15.2763, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-15.1735, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
