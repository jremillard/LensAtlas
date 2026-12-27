"""US8325424B2/table-11: zoom lens, 8 elements, 5.147 to 24.248 mm, f/3.34 to 6.2. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1466, 3.33816, 39.6377, 0.5, 14.5217, 1.908, 5.7131, 0.511017),
    2: (11.181, 4.20129, None, 6.7559, 5.5731, 6.0145, 5.8587, 0.484349),
    3: (24.2483, 6.20279, None, 11.866, 1.45, 15.8554, 2.4937, 0.491775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.47762e-05, 5.09518e-08, -1.9497e-09, 1.59565e-11),
    4: (0.0, 2.31527e-04, -2.90013e-06, 1.68839e-08, -5.66432e-11),
    5: (-3.52458, 2.23158e-03, -4.5331e-05, 1.14427e-06, -1.66385e-08),
    9: (-0.307449, -2.4443e-04, -4.77575e-06, 7.41211e-07, 2.49143e-07),
    14: (0.0, -6.50732e-05, 1.3443e-05, -7.09989e-07, 1.38939e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.48544, 0.7, (2.14422, 17.5)),  # 1
        (42.37542, 2.5, (1.883, 40.8)),
        (-54.64303, d3, None),
        (-24.97959, 0.9, (1.85976, 40.6)),
        (5.4827, 0.9678, None),  # 5
        (7.81948, 1.7, (2.0017, 20.6)),
        (20.38775, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.85241, 2.5, (1.85976, 40.6)),
        (-19.04782, 0.4, (1.84666, 23.8)),  # 10
        (4.26231, 0.6, None),
        (37.18501, 1.5, (1.883, 40.8)),
        (-13.6692, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-14.90167, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
