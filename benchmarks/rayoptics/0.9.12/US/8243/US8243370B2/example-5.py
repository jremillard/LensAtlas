"""US8243370B2/example-5: zoom lens, 9 elements, 6.17 to 21 mm, f/2.06 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d17, d19
    1: (6.17, 2.06, 33.72, 15.03, 3.95, 3.43),
    2: (13.58, 3.68, 18.82, 4.97, 13.64, 3.4),
    3: (21.0, 5.23, 12.43, 2.0, 23.32, 3.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -5.27895e-05, 1.81338e-06, -1.88246e-08, -6.84842e-12),
    2: (-2.29361, 7.28531e-04, -8.38169e-06, 2.59226e-07, -4.31878e-09),
    7: (-0.337129, -2.42071e-05, 2.11081e-06, -6.5487e-08, 2.35287e-09),
    8: (252686.0, 2.2881e-05, 3.61428e-06, -1.31477e-07, 3.73915e-09),
    16: (-222.899, 2.65127e-04, 7.29414e-06, 8.89745e-07, 0.0),
}  # fmt: skip


def rows(d4, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-89214.415, 1.5, (1.84954, 40.1)),  # 1
        (6.276, 2.9, None),
        (12.15, 1.8, (1.94595, 18)),
        (22.683, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.4, None),
        (8.872, 2.5, (1.84954, 40.1)),
        (-2370.177, 0.15, None),
        (6.886, 1.9, (1.7725, 49.6)),
        (-85.722, 0.5, (2.00069, 25.5)),  # 10
        (5.26, 1.0, None),
        (22.227, 1.5, (1.62299, 58.2)),
        (-10.0, 0.5, (1.65844, 50.9)),
        (7.424, 1.01, None),
        (7.771, 1.82, (1.58313, 59.4)),  # 15
        (-59.848, 0.2, None),
        (0.0, d17, None),
        (17.34, 1.8, (1.60311, 60.6)),
        (400.0, d19, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 20
        (0.0, 0.6, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
