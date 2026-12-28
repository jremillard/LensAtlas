"""US7940473B2/example-2: zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.65 to 3.31. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d30
    1: (5.18, 1.65, 30.1, 0.6, 27.118, 5.486, 8.782, 0.717672),
    2: (26.36, 2.87, 6.49, 19.646, 8.072, 1.473, 12.796, 0.716002),
    3: (81.78, 3.31, 2.1, 26.338, 1.38, 10.033, 4.235, 0.707235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.854, 6.18e-05, 2.66e-07, 1.06e-09, 4.55e-11),
    19: (-1.37, -1.56e-04, -6.64e-07, -2.44e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.067, 1.6, (1.84666, 23.8)),  # 1
        (30.297, 6.002, (1.60311, 60.6)),
        (-215.921, 0.2, None),
        (25.275, 3.311, (1.713, 53.9)),
        (59.018, d5, None),  # 5
        (73.408, 0.75, (1.883, 40.8)),
        (7.171, 1.938, None),
        (23.003, 0.7, (1.84666, 23.8)),
        (13.279, 1.926, None),
        (-24.043, 0.65, (1.7725, 49.6)),  # 10
        (37.971, 0.108, None),
        (16.471, 1.805, (1.92286, 18.9)),
        (-181.572, d13, None),
        (0.0, 2.05, None),  # 14: stop
        (10.833, 2.771, (1.6935, 53.2)),  # 15
        (34.423, 4.665, None),
        (124.516, 0.6, (1.84666, 23.8)),
        (16.229, 0.406, None),
        (17.535, 1.511, (1.58313, 59.4)),
        (-121.944, d20, None),  # 20
        (17.004, 3.154, (1.63854, 55.4)),
        (-14.321, 0.6, (1.84666, 23.8)),
        (-33.896, d23, None),
        (0.0, 0.31, (1.544, 60)),
        (0.0, 1.0, (1.514, 70)),  # 25
        (0.0, 0.26, (1.544, 60)),
        (0.0, 0.31, (1.544, 60)),
        (0.0, 1.154, None),
        (0.0, 0.5, (1.49, 70)),
        (0.0, d30, None),  # 30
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
