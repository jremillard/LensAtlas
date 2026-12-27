"""US8004772B2/table-59: zoom lens, 7 elements, 3.9 to 18.726 mm, f/2.8 to 6.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (3.8997, 2.802, 46.5205, 11.44, 1.2672, 3.6647, 1.025009),
    2: (10.4303, 5.33669, None, 2.9456, 11.9186, 1.118, 1.001391),
    3: (18.7259, 6.11778, None, 0.15, 21.1596, 1.4849, 1.010235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.18638e-04, -4.73036e-06, 3.76995e-08, 0.0),
    2: (-1.47866, 1.64875e-03, 1.0215e-05, -4.99629e-07, 2.42134e-08),
    5: (-0.449065, -9.97316e-05, 1.40893e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.774, 1.35, (1.883, 40.8)),  # 1
        (4.593, 1.669, None),
        (7.058, 1.6, (1.92287, 18.9)),
        (11.928, d4, None),
        (4.185, 2.0, (1.7725, 49.6)),  # 5
        (10.879, 0.5, (1.64769, 33.8)),
        (3.661, 0.48, None),
        (8.249, 0.5, (1.76183, 26.5)),
        (3.979, 2.0, (1.60311, 60.6)),
        (-10.518, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (45.651, 1.6, (1.60311, 60.6)),
        (-23.914, d13, None),
        (0.0, 1.4, (1.51633, 64.1)),
        (0.0, d15, None),  # 15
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
