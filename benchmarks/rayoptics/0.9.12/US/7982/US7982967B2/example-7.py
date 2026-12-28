"""US7982967B2/example-7: zoom lens, 11 elements, 4.39 to 35.84 mm, f/2.75 to 4.63. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d25
    1: (4.39, 2.75, 38.47, 0.7, 35.3, 9.92, 5.84, 5.5, 1.002872),
    2: (13.75, 3.75, 15.74, 16.48, 11.51, 5.81, 5.22, 14.75, 1.004777),
    3: (125.92, 6.0, 1.76, 55.87, 1.93, 1.49, 32.13, 3.42, 1.023721),
    4: (5.74, 2.96, 34.04, 2.94, 27.5, 8.23, 6.7, 6.55, 1.004919),
    5: (35.84, 4.63, 6.17, 36.93, 2.5, 6.55, 4.7, 22.6, 1.020329),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.774474, -2.49188e-05, -1.48696e-07, 3.86239e-09),
    14: (10.7707, 7.88392e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.87, 1.7, (1.8061, 33.3)),  # 1
        (47.383, 5.3, (1.497, 81.5)),
        (-431.126, 0.2, None),
        (48.175, 3.3, (1.60311, 60.6)),
        (347.98, d5, None),  # 5
        (89.863, 1.0, (1.883, 40.8)),
        (8.674, 5.4, None),
        (-41.171, 0.7, (1.883, 40.8)),
        (29.535, 0.2, None),
        (17.572, 2.2, (1.94595, 18)),  # 10
        (116.349, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.006, 3.0, (1.58313, 59.4)),
        (-36.04, 2.02, None),
        (22.063, 0.7, (1.84666, 23.9)),  # 15
        (8.394, 0.7, None),
        (83.073, 2.0, (1.48749, 70.2)),
        (-27.942, 0.3, None),
        (0.0, d19, None),
        (18.534, 2.0, (1.48749, 70.2)),  # 20
        (36.405, d21, None),
        (14.99, 1.0, (1.48749, 70.2)),
        (21.174, 1.77, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d25, None),  # 25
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
