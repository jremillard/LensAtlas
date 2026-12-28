"""US9874733B2/embodiment-3: zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.56 to 5.87. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d16, d19, d23
    1: (18.61, 3.56, 36.28, 37.19, 2.6, 8.93, 35.08),
    2: (34.0, 4.54, 21.89, 11.56, 6.71, 4.82, 50.06),
    3: (53.35, 5.87, 14.36, 1.0, 10.08, 1.45, 69.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (3.13499, -1.47012e-05, 5.83858e-07, -6.3128e-09, 2.60524e-11, -3.2373e-14),
    4: (0.320136, -9.21092e-05, 2.17424e-06, -3.05025e-08, 1.73686e-10, -3.75407e-13),
    5: (0.0, -6.33227e-05, 1.80297e-06, -2.55764e-08, 1.59451e-10, -3.46621e-13),
    6: (0.0, -3.23085e-05, 6.31488e-07, -1.01132e-08, 7.11828e-11, -1.57187e-13),
    21: (0.0, 2.78895e-05, 6.71425e-08, -8.06438e-10, 1.19632e-11, -4.70458e-14),
}  # fmt: skip


def rows(d6, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.227, 1.2, (1.60311, 60.6)),  # 1
        (14.538, 7.67, None),
        (57.781, 1.8, (1.52996, 55.8)),
        (19.165, 1.23, None),
        (24.881, 3.54, (1.607, 27)),  # 5
        (79.949, d6, None),
        (37.457, 2.4, (1.48749, 70.2)),
        (-58.433, 4.39, None),
        (-31.212, 0.6, (1.65844, 50.9)),
        (82.442, 2.59, None),  # 10
        (39.725, 3.09, (1.62523, 36.6)),
        (-32.748, 0.15, None),
        (33.079, 3.52, (1.48749, 70.2)),
        (-25.332, 0.6, (1.84666, 23.8)),
        (-139.681, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-95.354, 0.6, (1.6398, 34.5)),
        (11.175, 3.12, (1.68498, 31.4)),
        (49.778, d19, None),
        (211.111, 1.7, (1.52996, 55.8)),  # 20
        (202.405, 0.52, None),
        (-350.662, 2.11, (1.51633, 64.1)),
        (-32.135, d23, None),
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
