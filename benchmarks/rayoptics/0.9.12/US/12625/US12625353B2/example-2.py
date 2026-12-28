"""US12625353B2/example-2: zoom lens, 11 elements, 12.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (12.4, 4.1, 47.91, 19.82, 1.77, 4.41),
    2: (18.66, 5.1, 36.37, 10.85, 2.36, 12.78),
    3: (29.1, 6.4, 25.2, 1.88, 6.01, 18.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, 3.32711e-04, 1.73403e-06, -1.45204e-08),
    19: (0.0, 3.39522e-04, 1.63472e-06, -1.61755e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.396, 1.0, (1.7725, 49.6)),  # 1
        (13.292, 5.69, None),
        (-323.606, 1.0, (1.59282, 68.6)),
        (16.748, 2.92, None),
        (20.652, 2.29, (1.84666, 23.8)),  # 5
        (36.566, d6, None),
        (-301.068, 3.73, (1.48749, 70.2)),
        (-30.039, 4.78, None),
        (0.0, 0.5, None),  # 9: stop
        (19.485, 3.34, (1.83481, 42.7)),  # 10
        (-14.251, 1.9, (1.90366, 31.3)),
        (0.0, 4.14, None),
        (25.728, 1.0, (1.83481, 42.7)),
        (9.171, 3.79, (1.497, 81.5)),
        (-26.368, d15, None),  # 15
        (-23.072, 0.8, (1.51742, 52.4)),
        (82.694, 2.02, None),
        (-15.829, 2.0, (1.5311, 55.9)),
        (-21.57, d19, None),
        (-120.0, 4.42, (1.7725, 49.6)),  # 20
        (-27.671, 12.13, None),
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
