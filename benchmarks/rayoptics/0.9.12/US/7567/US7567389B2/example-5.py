"""US7567389B2/example-5: zoom lens, 9 elements, 3.753 to 18.012 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d7, d10, d16, d18, d20
    1: (3.753, 3.5, 38.601, 7.6412, 0.4079, 8.2412, 4.0366, 2.9477, 0.501705),
    2: (8.256, 4.719, 18.422, 4.3702, 3.6789, 4.9702, 1.2435, 9.0118, 0.502364),
    3: (18.012, 6.0, 8.739, 0.4, 7.6491, 1.0, 0.6535, 13.572, 0.501556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.169e-04, -9.6428e-06, 2.649e-07, -8.0563e-09),
    5: (0.0, -2.3013e-04, -9.0443e-06, 9.5299e-07, -4.2327e-08),
    12: (0.0, -1.1094e-03, 4.7004e-05, -2.3625e-05, 1.9117e-06),
    16: (0.0, 6.3701e-04, 2.6809e-04, -7.657e-05, 5.883e-06),
    17: (0.0, -4.4082e-04, 5.8445e-04, -9.2191e-05, 2.2598e-06),
    18: (0.0, 1.209e-04, 3.1909e-04, 3.7296e-06, -8.8357e-06),
}  # fmt: skip


def rows(d4, d7, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.293, 0.7, (1.8047, 40.95)),  # 1
        (6.632, 2.825, None),
        (0.0, 8.5, (1.90366, 31.31)),
        (0.0, d4, None),
        (10.559, 2.1, (1.58913, 61.24)),  # 5
        (-8.492, 0.4, (1.84666, 23.78)),
        (-11.287, d7, None),
        (-10.942, 0.4, (1.8061, 40.73)),
        (4.505, 1.2, (1.92286, 20.88)),
        (13.597, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (4.197, 1.65, (1.58913, 61.24)),
        (-18.281, 0.1, None),
        (55.23, 0.4, (1.834, 37.35)),
        (2.788, 2.25, (1.58913, 61.24)),  # 15
        (-16.311, d16, None),
        (27.631, 0.7, (1.53048, 55.72)),
        (5.912, d18, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
