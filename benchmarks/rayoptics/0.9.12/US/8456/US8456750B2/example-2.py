"""US8456750B2/example-2: zoom lens, 6 elements, 4.066 to 19.162 mm, f/2.82 to 7.04. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.066, 2.82, 40.02, 11.869, 4.132),
    2: (8.826, 4.15, 20.51, 4.093, 9.136),
    3: (19.162, 7.04, 9.63, 0.51, 20.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.326, -1.48e-04, -2.6613e-05, 4.8951e-06, -2.1788e-07),
    4: (0.0, -1.0459e-03, -2.3503e-05, 3.277e-06, -2.6985e-07),
    6: (-0.631, -3.7263e-04, 1.5056e-05, -2.0033e-06, 0.0),
    12: (0.0, 8.08393e-04, -4.095e-05, 1.295e-06, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-253.035, 0.7, (1.741, 52.7)),  # 1
        (4.5615, 1.15, None),
        (7.9749, 1.6, (1.6328, 23.4)),
        (23.3034, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.2777, 1.6, (1.76802, 49.2)),
        (-7.4133, 0.4, (1.84666, 23.8)),
        (-23.8156, 0.1, None),
        (4.581, 1.0, (1.6328, 23.4)),
        (2.7041, d10, None),  # 10
        (173.8613, 1.55, (1.5311, 56)),
        (-8.7671, 1.951, None),
        (0.0, 0.71, (1.5168, 64.1)),
        (0.0, 0.9, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
