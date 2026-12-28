"""US8514495B2/table-1: zoom lens, 6 elements, 3.61 to 10.27 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.61, 3.5, 36.8, 7.413, 2.001, 1.973, 1.030241),
    2: (5.21, 4.3, 25.4, 4.689, 4.689, 2.009, 1.030353),
    3: (10.27, 6.0, 12.8, 0.297, 1.139, 9.951, 1.030459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.819e-03, 2.222e-04, -1.626e-05, 4.628e-06),
    4: (0.0, -7.711e-04, -1.197e-04, 8.581e-05, -1.169e-05),
    6: (0.0, -2.333e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.971e-03, 0.0, 0.0, 0.0),
    10: (0.0, -1.211e-03, -1.135e-04, 3.216e-05, 0.0),
    11: (0.0, -1.423e-03, -7.063e-05, 2.382e-05, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-144.433, 0.5, (1.6968, 55.5)),  # 1
        (3.085, 0.928, None),
        (7.992, 4.226, (1.63548, 23.9)),
        (42.998, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.01, 1.438, (1.59201, 67)),
        (-7.647, 0.4, None),
        (9.822, 0.688, (1.60641, 27.2)),
        (3.194, d9, None),
        (0.0, 0.986, (1.54358, 55.7)),  # 10
        (-12.9, d11, None),
        (19.458, 4.423, (1.60641, 27.2)),
        (15.0, d13, None),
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
