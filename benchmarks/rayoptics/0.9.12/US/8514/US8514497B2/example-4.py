"""US8514497B2/example-4: zoom lens, 6 elements, 4.63 to 17.87 mm, f/2.86 to 5.96. RayOptics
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
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (4.63, 2.86, 39.93, 11.9, 4.33, 2.71, 1.01046),
    2: (11.34, 4.43, 18.87, 2.68, 11.1, 2.98, 1.022113),
    3: (17.87, 5.96, 12.23, 0.35, 17.86, 3.25, 1.059561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.01391, 6.34824e-04, 9.99188e-06, -3.14694e-07, 1.08762e-08),
    5: (-0.843192, 1.12661e-03, 4.84084e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.111, 1.05, (1.91082, 35.3)),  # 1: stop
        (4.938, 1.4, None),
        (7.301, 1.44, (2.10225, 16.8)),
        (11.655, d4, None),
        (3.781, 1.75, (1.85135, 40.1)),  # 5
        (11.461, 0.5, (1.92286, 20.9)),
        (3.303, 0.65, None),
        (9.556, 1.02, (1.7725, 49.6)),
        (-16.295, d9, None),
        (24.649, 1.34, (1.60311, 60.6)),  # 10
        (-35.341, d11, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, d13, None),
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
