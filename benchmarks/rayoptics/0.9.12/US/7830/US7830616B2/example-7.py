"""US7830616B2/example-7: zoom lens, 6 elements, 7.01 to 19.76 mm, f/3.2 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (7.01, 3.2, 31.5, 8.29, 4.6, 2.17),
    2: (11.81, 4.3, None, 3.68, 9.03, 1.69),
    3: (19.76, 6.1, None, 0.87, 15.61, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.14, 3.6165e-04, -1.3854e-06, 0.0),
    7: (3.56, 6.576e-04, 1.063e-05, -2.6831e-06),
    11: (0.0, -9.5386e-04, 1.7544e-04, -4.6617e-06),
    12: (2.16, 2.348e-04, 1.4068e-04, -2.3633e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-55.4526, 0.8, (1.8348, 42.7)),  # 1
        (8.8195, 1.6, None),
        (8.6331, 1.1, (1.946, 18)),
        (11.5035, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.3365, 1.3, (1.592, 67.1)),
        (-15.2704, 0.1, None),
        (5.9716, 1.4, (1.755, 52.3)),
        (-19.3366, 0.5, (1.801, 35)),
        (2.8474, d10, None),  # 10
        (-306.9483, 1.7, (1.5327, 56.2)),
        (-8.636, d12, None),
        (0.0, 0.3, (1.5444, 70.5)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5163, 64.1)),  # 15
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
