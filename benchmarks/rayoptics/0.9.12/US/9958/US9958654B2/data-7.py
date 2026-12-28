"""US9958654B2/data-7: zoom lens, 10 elements, 3.09 to 17.97 mm, f/1.78 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.09, 1.78, 27.02, 0.65, 7.98, 2.71, 2.6),
    2: (8.32, 1.85, 10.71, 5.31, 3.32, 1.73, 3.58),
    3: (17.97, 1.85, 5.01, 7.93, 0.7, 2.5, 2.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.33532e-03, -8.94428e-05, 1.33608e-05, -1.41087e-06),
    14: (0.0, 1.69663e-03, -6.03799e-05, 0.0, 0.0),
    17: (0.0, -5.66209e-04, 4.67397e-05, -2.10539e-05, 1.15405e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.618, 0.6, (1.95906, 17.5)),  # 1
        (19.207, 2.56, (1.7725, 49.6)),
        (-64.962, 0.15, None),
        (9.419, 1.76, (1.7725, 49.6)),
        (15.871, d5, None),  # 5
        (22.381, 0.35, (1.91082, 35.3)),
        (4.385, 1.87, None),
        (-6.713, 0.3, (1.7725, 49.6)),
        (7.619, 0.58, None),
        (10.22, 0.93, (1.95906, 17.5)),  # 10
        (-78.242, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.247, 1.96, (1.76802, 49.2)),
        (-12.738, 0.15, None),
        (17.148, 0.35, (1.85478, 24.8)),  # 15
        (4.072, d16, None),
        (8.435, 1.97, (1.76802, 49.2)),
        (-5.401, 0.3, (1.95906, 17.5)),
        (-11.557, d19, None),
        (0.0, 0.8, (1.51, 60)),  # 20
        (0.0, 1.1, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
