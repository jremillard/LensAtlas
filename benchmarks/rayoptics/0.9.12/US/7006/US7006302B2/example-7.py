"""US7006302B2/example-7: zoom lens, 8 elements, 39.3 to 145 mm, f/6.2 to 13.45. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.3, 6.2, 28.0, 5.0, 9.68, 8.53),
    2: (75.5, 9.1, 15.58, 11.3, 4.98, 24.65),
    3: (145.0, 13.45, 8.36, 17.23, 1.2, 51.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.38358e-04, 2.38063e-06, -4.04123e-08, 6.37361e-09),
    10: (0.0, 5.61368e-04, 6.64717e-06, -2.28781e-07, 1.53151e-08),
    13: (-3.341, -9.45199e-06, -1.85763e-06, 3.83692e-08, -8.96675e-11),
    14: (0.0, -1.2783e-04, -2.88552e-06, 2.81282e-08, -7.02507e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.48, 1.2, (1.84666, 23.78)),  # 1
        (-24.497, 0.2, None),
        (22.917, 4.04, (1.497, 81.54)),
        (-49.504, d4, None),
        (0.0, 1.2, None),  # 5: stop
        (-23.414, 1.0, (1.8061, 40.92)),
        (7.144, 2.18, (1.62004, 36.26)),
        (-45.233, 0.5, None),
        (10.841, 2.5, (1.58313, 59.38)),
        (26.817, 1.52, None),  # 10
        (-42.009, 3.09, (1.54072, 47.23)),
        (-10.509, d12, None),
        (-23.667, 2.5, (1.52542, 55.78)),
        (-27.641, 2.5, None),
        (-10.189, 1.5, (1.788, 47.37)),  # 15
        (-167.91, d16, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
