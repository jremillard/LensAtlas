"""US7599125B2/example-1: zoom lens, 11 elements, 5.09 to 17.47 mm, f/2.85 to 5.25. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d21, d23
    1: (5.09, 2.85, 41.52, 0.6, 8.14, 7.45, 2.88, 2.44),
    2: (9.59, 3.6, None, 5.57, 3.17, 5.09, 5.26, 2.42),
    3: (17.47, 5.25, None, 8.25, 0.6, 1.0, 9.03, 2.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.26568e-05, -5.17282e-10, -1.7547e-11, 4.9469e-12),
    8: (0.0, -3.16635e-05, 8.44649e-09, 1.05767e-08, -1.99626e-10),
    9: (0.0, -8.17482e-05, 5.93052e-06, -2.63197e-08, 2.40547e-10),
    10: (0.0, -1.86445e-04, 8.20271e-07, 3.64313e-07, -7.9516e-09),
    15: (0.0, -7.41375e-04, 3.05688e-06, -1.71614e-06, 9.84684e-09),
    16: (0.0, 6.4364e-05, 1.78136e-05, -3.05757e-06, 6.5374e-08),
    23: (0.0, -2.6398e-04, 1.16721e-05, -3.52007e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.844, 0.8, (2.00069, 25.46)),  # 1
        (9.2, 2.4, None),
        (0.0, 8.2, (1.90366, 31.31)),
        (0.0, 0.16, None),
        (193.397, 1.31, (1.834, 37.16)),  # 5
        (-49.493, 0.15, None),
        (34.261, 2.16, (1.6935, 53.21)),
        (-14.647, d8, None),
        (-13.352, 0.7, (1.83481, 42.71)),
        (22.682, 0.44, None),  # 10
        (252.82, 1.86, (1.92286, 20.88)),
        (-12.842, 0.6, (1.883, 40.76)),
        (-167.984, d13, None),
        (0.0, d14, None),  # 14: stop
        (8.002, 2.96, (1.497, 81.54)),  # 15
        (-14.66, 0.15, None),
        (30.743, 2.97, (1.497, 81.54)),
        (-10.966, 0.15, None),
        (10.806, 2.98, (1.497, 81.54)),
        (-15.508, 0.6, (2.00069, 25.46)),  # 20
        (4.386, d21, None),
        (38.115, 1.63, (1.84666, 23.78)),
        (-21.313, d23, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
