"""US8605365B2/table-9: zoom lens, 8 elements, 2.69 to 7.8 mm, f/1.34 to 2.42. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.69, 1.34, 65.3, 12.132, 9.614, 5.96175),
    2: (7.8, 2.42, 21.9, 1.909, 1.582, 13.993831),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -5.863e-05, 1.065e-06, 8.561e-08),
    12: (0.0, 5.909e-04, 2.565e-06, 2.859e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.799, 1.0, (1.804, 46.6)),  # 1
        (9.066, 3.02, None),
        (16.832, 0.99, (1.7725, 49.6)),
        (6.954, 4.97, None),
        (-17.319, 0.8, (1.51742, 52.4)),  # 5
        (10.634, 2.71, (1.84666, 23.8)),
        (79.205, d7, None),
        (0.0, d8, None),  # 8: stop
        (9.476, 2.05, (1.618, 63.4)),
        (14.942, 0.1, None),  # 10
        (9.355, 4.19, (1.58636, 60.9)),
        (-88.878, 0.5, None),
        (31.041, 0.8, (1.84666, 23.8)),
        (6.681, 4.46, (1.51823, 59)),
        (-13.041, 1.0, None),  # 15
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
