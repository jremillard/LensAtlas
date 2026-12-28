"""US8958007B2/example-2: zoom lens, 10 elements, 18.5 to 54 mm, f/3.49 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d21
    1: (18.5, 3.49, 36.44, 36.82, 2.49, 1.65, 37.98),
    2: (32.89, 4.39, 22.55, 12.58, 2.93, 1.21, 52.51),
    3: (54.0, 5.8, 14.2, 0.95, 3.6, 0.54, 74.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -3.67398e-05, -1.79951e-08, -2.58363e-09, 2.55887e-11),
}  # fmt: skip


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (234.122, 3.3, (1.51633, 64.1)),  # 1
        (-369.717, 0.5, None),
        (38.841, 1.5, (1.713, 53.9)),
        (18.094, 7.04, None),
        (174.872, 1.2, (1.7725, 49.6)),  # 5
        (21.288, 4.85, None),
        (24.017, 3.2, (1.76182, 26.5)),
        (47.796, d8, None),
        (56.124, 2.0, (1.51633, 64.1)),
        (-696.875, d10, None),  # 10
        (-33.197, 0.9, (1.7725, 49.6)),
        (-249.811, d12, None),
        (25.574, 2.8, (1.60311, 60.6)),
        (-58.349, 1.04, None),
        (0.0, 0.99, None),  # 15: stop
        (17.607, 2.5, (1.60311, 60.6)),
        (55.288, 2.76, None),
        (-100.236, 0.7, (1.738, 32.3)),
        (18.766, 3.06, None),
        (47.624, 2.5, (1.58313, 59.4)),  # 20
        (-38.69, d21, None),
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
