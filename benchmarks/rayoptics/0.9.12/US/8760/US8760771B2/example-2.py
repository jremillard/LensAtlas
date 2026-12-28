"""US8760771B2/example-2: zoom lens, 13 elements, 18.59 to 45 mm, f/3.59 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d10, d12, d14, d23, d25
    1: (18.59, 3.59, 36.31, 23.35, 3.02, 1.88, 4.27, 35.698088),
    2: (24.0, 4.06, 29.65, 15.6, 3.73, 1.16, 3.24, 42.76888),
    3: (45.0, 5.95, 16.89, 2.1, 3.73, 1.17, 1.3, 68.320329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -2.73707e-05, -2.63537e-08, 1.01748e-09, -1.40793e-11, -1.53554e-22),
}  # fmt: skip


def rows(d10, d12, d14, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (57.445, 4.55, (1.60311, 60.6)),
        (219.037, 0.5, None),
        (36.443, 1.45, (1.83481, 42.7)),
        (14.175, 7.58, None),  # 5
        (-619.065, 1.2, (1.7725, 49.6)),
        (25.691, 3.98, None),
        (23.423, 4.9, (1.80518, 25.4)),
        (200.752, 1.1, (1.804, 46.6)),
        (41.851, d10, None),  # 10
        (-229.585, 1.73, (1.60311, 60.6)),
        (-34.65, d12, None),
        (-32.574, 0.7, (1.834, 37.2)),
        (-276.813, d14, None),
        (28.173, 3.13, (1.63854, 55.4)),  # 15
        (-53.605, 1.04, None),
        (0.0, 3.3, None),  # 17: stop
        (22.851, 4.24, (1.60311, 60.6)),
        (-21.794, 0.75, (1.85026, 32.3)),
        (-162.935, 2.71, None),  # 20
        (-40.305, 0.7, (1.7495, 35.3)),
        (15.099, 1.99, (1.84666, 23.8)),
        (25.535, d23, None),
        (103.888, 3.69, (1.58313, 59.4)),
        (-22.955, d25, None),  # 25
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
