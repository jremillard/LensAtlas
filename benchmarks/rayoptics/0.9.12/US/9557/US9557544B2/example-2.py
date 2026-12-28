"""US9557544B2/example-2: zoom lens, 5 elements, 2.89 to 8.86 mm, f/1.65 to 2.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11
    1: (2.89, 1.65, 36.1, 6.73, 5.92, 4.11),
    2: (5.1, 2.07, 18.3, 2.45, 3.73, 6.3),
    3: (8.86, 2.8, 10.2, 2.59, 0.0, 10.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.214873, -9.10884e-04, 3.26896e-05, -6.86925e-06, 1.41488e-07),
    7: (0.0, 5.26521e-04, 1.07717e-04, -2.31364e-05, 1.15326e-06),
}  # fmt: skip


def rows(d4, d5, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.979, 0.5, (1.83481, 42.7)),  # 1
        (5.971, 0.52, None),
        (6.392, 1.11, (2.10205, 16.8)),
        (9.351, d4, None),
        (0.0, d5, None),  # 5: stop
        (4.279, 2.38, (1.58313, 59.4)),
        (-48.85, 0.25, None),
        (13.046, 0.5, (1.84666, 23.9)),
        (4.0, 0.48, None),
        (5.967, 1.96, (1.713, 53.9)),  # 10
        (-15.011, d11, None),
        (0.0, 1.6, (1.51, 60)),
        (0.0, 1.22, None),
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
