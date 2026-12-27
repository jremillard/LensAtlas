"""US9182575B2/embodiment-8: zoom lens, 7 elements, 4.27 to 20.486 mm, f/2.45 to 6.21. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.27, 2.44803, 41.6796, 12.3267, 2.0724, 4.1921, 1.033598),
    2: (10.4414, 3.71028, None, 2.5746, 7.8501, 5.6399, 1.040405),
    3: (20.4858, 6.2065, None, 0.15, 23.0014, 1.49, 1.029147),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.22751e-04, -5.57619e-06, 5.24555e-08, 7.84525e-10, 2.86538e-11, 3.52576e-13, -2.47398e-14),
    2: (-1.47289, 1.49495e-03, 1.6346e-06, 2.30658e-07, 3.22245e-09, 1.59094e-11, 4.57897e-12, 9.80534e-13),
    5: (-0.391335, -1.31856e-04, 1.04723e-05, -2.19704e-07, -1.31946e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.35, 0.1, (1.883, 40.8)),  # 1
        (4.634, 1.801, None),
        (7.028, 0.892, (1.92287, 18.9)),
        (11.213, d4, None),
        (4.233, 2.0, (1.7725, 49.6)),  # 5
        (9.101, 0.5, (1.64769, 33.8)),
        (3.65, 0.48, None),
        (8.196, 0.5, (1.76183, 26.5)),
        (4.031, 2.0, (1.60311, 60.6)),
        (-11.565, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (35.71, 0.535, (1.60311, 60.6)),
        (-38.289, d13, None),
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
