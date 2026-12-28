"""US8625204B2/example-4: zoom lens, 7 elements, 5.12 to 39.17 mm, f/3.51 to 6.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15
    1: (5.12, 3.51, 33.04, 1.19, 23.41, 5.24, 3.71),
    2: (6.58, 3.67, 28.7, 3.03, 17.47, 4.49, 5.08),
    3: (39.17, 6.24, 5.65, 20.47, 0.7, 15.55, 4.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.03001, 3.35565e-04, 1.81345e-06, -9.10959e-09),
    9: (-0.78061, 1.21611e-03, -1.61993e-05, 2.81257e-05),
    10: (-7.0, 1.15353e-03, -7.26556e-06, 3.60647e-05),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.427, 0.6, (1.92286, 18.9)),  # 1
        (18.571, 2.35, (1.7725, 49.6)),
        (90.126, d3, None),
        (-73.756, 0.3, (1.80604, 40.8)),
        (5.789, 2.16, None),  # 5
        (9.351, 1.75, (1.95906, 17.5)),
        (15.293, d7, None),
        (0.0, -0.4, None),  # 8: stop
        (4.014, 1.52, (1.58313, 59.4)),
        (61.92, 0.2, None),  # 10
        (4.145, 0.4, (1.94595, 18)),
        (3.009, 1.4, None),
        (0.0, d13, None),
        (16.735, 1.09, (1.51633, 64.1)),
        (-16310.269, d15, None),  # 15
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.97, None),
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
