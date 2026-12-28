"""US8213092B2/embodiment-5: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.24 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.24, 35.48, 30.33, 1.28, 4.09, 3.55),
    2: (18.8, 4.34, 11.65, 4.83, 7.75, 12.29, 5.1),
    3: (34.8, 7.0, 6.35, 1.74, 11.1, 27.74, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (202.548, 3.42716e-05, -3.35143e-07, 4.20559e-09, -9.5527e-12),
    2: (-1.47758, 3.24817e-04, -6.25951e-07, 7.04855e-09, 1.0212e-10),
    6: (0.224452, -7.39348e-05, -5.04601e-07, 2.72153e-08, 3.30535e-09),
    7: (-106.849, 5.38265e-05, 3.80638e-07, 1.10839e-07, 3.07414e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-153.671, 1.3, (1.84862, 40)),  # 1
        (7.346, 2.71, None),
        (12.755, 2.0, (1.94595, 18)),
        (24.318, d4, None),
        (0.0, -0.6, None),  # 5: stop
        (9.266, 2.5, (1.76414, 49)),
        (173.548, 0.38, None),
        (8.427, 2.0, (1.804, 46.6)),
        (-27.461, 0.6, (2.0033, 28.3)),
        (5.951, 1.3, None),  # 10
        (31.778, 1.5, (1.744, 44.8)),
        (-24.032, 0.0, None),
        (0.0, d13, None),
        (-12.016, 0.65, (1.70154, 41.2)),
        (-14.329, -0.25, None),  # 15
        (0.0, d16, None),
        (30.345, 1.65, (1.60311, 60.6)),
        (-64.644, d18, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.64, None),  # 20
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
