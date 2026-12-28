"""US8208207B2/table-13: zoom lens, 6 elements, 4.17 to 20.225 mm, f/3.6 to 5.95. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.17, 3.6, 50.7, 14.268, 2.111, 1.65),
    2: (11.0, 6.104, 20.2, 3.665, 3.687, 5.812),
    3: (20.225, 5.95, 11.7, 1.081, 11.533, 8.912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.287e-03, -2.604e-05, -9.489e-08, 2.626e-09),
    2: (0.0, -3.539e-04, 7.47e-06, 6.516e-06, -3.895e-07),
    3: (0.0, -2.042e-03, -9.88e-05, 7e-06, -1.005e-07),
    4: (0.0, -1.6e-03, -1.173e-04, 8.707e-06, -1.599e-07),
    6: (0.0, 3.148e-04, 1.175e-04, 0.0, 0.0),
    7: (0.0, 2.336e-03, 2.121e-04, -2.756e-05, 0.0),
    10: (0.0, 3.1e-03, -3.532e-04, -1.472e-04, 0.0),
    11: (0.0, 7.141e-03, -2.59e-05, -9.649e-05, 0.0),
    12: (0.0, -3.301e-05, -3.063e-06, 1.229e-07, 0.0),
    13: (0.0, -1.472e-04, -4.845e-06, 2.396e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (175.353, 0.55, (1.85135, 40.1)),  # 1
        (4.865, 1.677, None),
        (6.482, 1.342, (2.00178, 19.3)),
        (9.735, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.148, 1.783, (1.61881, 63.8)),
        (-48.578, 0.1, None),
        (7.329, 1.511, (1.497, 81.6)),
        (20.199, 0.243, None),
        (-29.483, 1.356, (1.84666, 23.8)),  # 10
        (6.131, d11, None),
        (10.034, 1.511, (1.54358, 55.7)),
        (32.048, d13, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.586891, None),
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
