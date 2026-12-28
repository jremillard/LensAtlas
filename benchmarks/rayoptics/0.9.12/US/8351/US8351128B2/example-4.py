"""US8351128B2/example-4: zoom lens, 6 elements, 5.14 to 16.06 mm, f/2.87 to 5.25. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (5.14, 2.87, 33.29, 13.14, 4.38, 3.64),
    2: (12.42, 4.45, 17.32, 3.47, 12.09, 3.35),
    3: (19.7, 6.1, 11.13, 0.88, 19.38, 3.39),
    4: (8.79, 3.67, 23.79, 6.37, 8.45, 3.34),
    5: (16.06, 5.25, 13.56, 1.88, 15.74, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-100.455, -2.87034e-04, 1.09221e-05, -1.0933e-07, 2.18836e-10),
    2: (-2.90456, 1.50884e-03, -1.55942e-05, 7.48056e-07, 3.24702e-09),
    6: (-0.899595, 1.17592e-03, 1.59749e-05, 4.25349e-06, -2.13506e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.057, 1.25, (1.84954, 40.1)),  # 1
        (4.772, 1.63, None),
        (7.282, 1.9, (1.92286, 18.9)),
        (11.104, d4, None),
        (0.0, -0.5, None),  # 5: stop
        (4.009, 1.7, (1.84954, 40.1)),
        (15.418, 0.5, (1.80809, 22.8)),
        (3.345, 0.68, None),
        (9.832, 1.05, (1.7725, 49.6)),
        (-25.356, 0.15, None),  # 10
        (0.0, d11, None),
        (40.803, 1.4, (1.60311, 60.6)),
        (-23.082, d13, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 15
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
