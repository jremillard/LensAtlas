"""US12645058B2/example-5: zoom lens, 11 elements, 49.71 to 201.95 mm, f/5.1 to 7.24. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18, d20
    1: (49.71, 5.1, 15.36, 2.0, 20.48, 5.55, 14.9, 9.57, 15.0),
    2: (102.75, 6.27, 7.57, 34.98, 13.79, 3.67, 12.37, 26.57, 9.1),
    3: (201.95, 7.24, 3.87, 59.15, 4.13, 3.68, 6.67, 37.86, 13.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 1.89753e-07, -1.83776e-08, 1.98799e-10, 0.0, 0.0),
    15: (0.0, 4.67419e-05, 1.45817e-07, -7.40629e-09, 2.95336e-10, -3.48988e-12),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.46, 1.5, (1.91082, 35.2)),  # 1
        (34.45, 5.15, (1.497, 81.5)),
        (-575.893, d3, None),
        (-55.662, 0.8, (1.7725, 49.6)),
        (15.39, 2.23, (2.0509, 26.9)),  # 5
        (28.747, d6, None),
        (0.0, 0.38, None),  # 7: stop
        (19.339, 3.3, (1.48749, 70.2)),
        (-60.917, 2.42, None),
        (-18.996, 1.0, (1.84666, 23.9)),  # 10
        (-30.81, d11, None),
        (40.899, 3.39, (1.497, 81.5)),
        (-20.594, 3.03, None),
        (-20.033, 1.9, (1.5311, 55.9)),
        (-31.946, d15, None),  # 15
        (-61.564, 1.5, (1.89286, 20.4)),
        (-26.333, 0.7, (1.7725, 49.6)),
        (25.922, d18, None),
        (-427.813, 2.34, (1.58419, 69.2)),
        (-51.504, d20, None),  # 20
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
