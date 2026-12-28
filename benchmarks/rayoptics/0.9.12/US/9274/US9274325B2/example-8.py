"""US9274325B2/example-8: zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (56.6, 4.5, 13.57, 1.56, 20.96, 2.0, 6.98, 21.29),
    2: (136.0, 5.93, 5.74, 26.82, 6.73, 2.98, 12.2, 29.32),
    3: (195.0, 6.45, 4.01, 35.74, 0.8, 2.1, 12.35, 35.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -7.25041e-06, 7.89743e-07, 1.06878e-08, -2.39056e-10, 1.46728e-12),
    18: (0.0, 1.09767e-04, 1.3992e-06, 5.51587e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.649, 3.0, (1.48749, 70.2)),  # 1
        (161.693, 0.2, None),
        (73.065, 1.5, (1.8061, 40.9)),
        (33.142, 5.2, (1.48749, 70.2)),
        (-238.77, d5, None),  # 5
        (-84.105, 0.9, (1.72, 50.2)),
        (17.89, 2.7, (1.84666, 23.9)),
        (51.604, 1.57, None),
        (-57.183, 0.9, (1.883, 40.8)),
        (198.37, d10, None),  # 10
        (21.412, 3.6, (1.66672, 48.3)),
        (-376.397, 1.9, None),
        (16.155, 5.0, (1.497, 81.5)),
        (-94.067, 0.9, (1.84666, 23.9)),
        (27.936, 2.9, None),  # 15
        (0.0, 3.1, None),  # 16: stop
        (126.105, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-66.878, 1.5, (1.8061, 33.3)),
        (-18.09, 0.6, (1.6935, 53.2)),  # 20
        (24.983, 3.04, None),
        (17.878, 2.8, (1.48749, 70.2)),
        (-31.416, d23, None),
        (3100.554, 0.6, (1.6968, 55.5)),
        (11.657, 2.0, (1.54072, 47.2)),  # 25
        (33.94, d26, None),
        (-34.985, 3.3, (1.762, 40.1)),
        (-14.261, 1.0, (1.51633, 64.1)),
        (-188.963, d29, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, 2.37, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
