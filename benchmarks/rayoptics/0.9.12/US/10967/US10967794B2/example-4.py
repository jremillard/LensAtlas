"""US10967794B2/example-4: zoom lens, 9 elements, 0.865 to 1.825 mm, f/4.01 to 6.04. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (0.865, 4.00617, None, 4.826, 1.9924),
    2: (1.8254, 6.04085, 52.699, 1.026, 5.7924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (600.0, -5.37061e-03, 4.61858e-04, -2.02896e-05, 4.05338e-07, 4.52849e-21),
    4: (-0.7248, -1.92756e-02, 5.70648e-04, 2.40775e-05, -6.23575e-06, 0.0),
    7: (-4.28166, 1.01131e-02, -3.21492e-03, 1.67172e-03, -4.19872e-04, 0.0),
    8: (0.0, -1.72318e-02, -1.61759e-02, 3.67025e-02, -2.9733e-02, 0.0),
    10: (48.72, -2.64065e-02, -5.66206e-03, 1.67805e-01, -3.93868e-01, 0.0),
    16: (-0.264392, -1.84968e-03, 6.3955e-04, -1.0979e-04, 1.56268e-06, 0.0),
    17: (-0.0334123, 1.36615e-02, -7.07646e-04, -1.51665e-05, -6.3315e-10, 0.0),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.8645, 1.2403, (2.001, 29.1)),  # 1
        (5.3973, 5.1834, None),
        (-104.4216, 0.7662, (1.8047, 41)),
        (1.8179, 1.0519, None),
        (5.1971, 1.7331, (2.1042, 17)),  # 5
        (30.2286, d6, None),
        (3.7934, 2.232, (1.9515, 29.8)),
        (67.1727, 0.1007, None),
        (0.0, 0.2599, None),  # 9: stop
        (-7.9943, 0.3755, (1.772, 50)),  # 10
        (-1.8445, 0.005, (1.56732, 42.8)),
        (-1.8445, 0.3, (2.00272, 19.3)),
        (77.5773, 0.3066, None),
        (15.2749, 0.5224, (1.58144, 40.9)),
        (-3.5993, d15, None),  # 15
        (8.0353, 1.4847, (1.80998, 40.9)),
        (-4.4855, 0.9036, None),
        (0.0, 0.7, (1.5168, 64.2)),
        (0.0, 0.1, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
