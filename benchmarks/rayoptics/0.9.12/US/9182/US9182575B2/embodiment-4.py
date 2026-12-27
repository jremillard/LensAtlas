"""US9182575B2/embodiment-4: zoom lens, 8 elements, 4.636 to 22.022 mm, f/2.9 to 6.12. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.6355, 2.89659, 41.291, 15.054, 4.736, 2.382, 0.831408),
    2: (10.1748, 4.46169, None, 4.438, 9.521, 3.604, 0.83347),
    3: (22.0218, 6.12235, None, 0.3, 23.418, 2.978, 0.688026),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.6647e-05, -1.47019e-06, 1.64608e-07, -3.66265e-09, 1.71491e-11, 3.69371e-13, -4.12022e-15),
    2: (-0.743416, 3.61467e-05, -1.18123e-05, 1.59746e-06, -1.19135e-07, 5.16044e-09, -1.12667e-10, 9.02143e-13),
    5: (0.0, -2.7401e-04, -3.07773e-05, 1.13844e-05, -2.72034e-06, 3.0931e-07, -1.35981e-08, 0.0),
    14: (0.0, -3.97245e-04, -1.62382e-05, 6.14516e-06, -4.16218e-07, 1.39981e-09, 4.13302e-10, -6.82361e-12),
    15: (0.0, -2.29091e-04, -4.29717e-05, 9.36646e-06, -5.93566e-07, 5.24991e-09, 4.02615e-10, -7.10074e-12),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.983, 0.3, (1.8047, 41)),  # 1
        (4.86, 2.122, None),
        (9.188, 1.454, (2.00272, 19.3)),
        (15.842, d4, None),
        (5.806, 1.19, (1.80436, 40.9)),  # 5
        (28.108, 0.15, None),
        (5.419, 1.491, (1.497, 81.6)),
        (23.254, 0.01, (1.56732, 42.8)),
        (23.254, 0.3, (1.84666, 23.8)),
        (3.877, 0.635, None),  # 10
        (23.306, 0.71, (1.83481, 42.7)),
        (-23.306, 0.423, None),
        (0.0, d13, None),  # 13: stop
        (20.071, 1.443, (1.52996, 55.8)),
        (-38.109, d15, None),  # 15
        (0.0, 0.78, (1.5168, 64.2)),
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
