"""US12393002B2/example-7: zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d26, d28, d32
    1: (11.33, 4.08, 62.32, 31.65, 1.4, 8.34, 16.69),
    2: (16.77, 4.08, None, 14.8, 1.53, 9.17, 22.62),
    3: (23.3, 4.12, None, 3.48, 2.5, 9.32, 28.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.28829e-05, -3.12387e-07, 1.01671e-09, -2.11222e-12, 2.79184e-15, -1.84122e-18),
    4: (-0.55694, 8.13645e-05, -2.68703e-07, -1.48487e-10, 4.9439e-12, -1.70106e-14, 1.6871e-17),
    25: (0.0, -2.30258e-05, -6.54896e-08, 1.46618e-10, -1.94958e-12, 6.26213e-15, 0.0),
    30: (0.0, 4.62125e-05, 1.3724e-08, 4.45799e-10, -4.841e-12, 1.52924e-14, 0.0),
}  # fmt: skip


def rows(d10, d26, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.081, 2.1, (1.76385, 48.5)),  # 1
        (20.763, 7.83, None),
        (39.376, 2.6, (1.58313, 59.4)),
        (19.086, 12.09, None),
        (-149.535, 1.3, (1.497, 81.5)),  # 5
        (42.685, 3.55, None),
        (-195.828, 1.2, (1.43875, 94.7)),
        (27.111, 1.08, None),
        (34.838, 4.66, (1.72047, 34.7)),
        (-508.78, d10, None),  # 10
        (0.0, 0.5, None),
        (22.1, 0.9, (1.883, 40.8)),
        (13.09, 5.48, (1.51633, 64.1)),
        (-22.254, 1.47, None),
        (-21.928, 0.7, (1.83481, 42.7)),  # 15
        (20.583, 3.0, (2.00069, 25.5)),
        (-124.353, 1.0, None),
        (0.0, 2.22, None),  # 18: stop
        (28.757, 0.8, (2.0509, 26.9)),
        (16.081, 6.47, (1.497, 81.5)),  # 20
        (-17.564, 0.8, (1.755, 52.3)),
        (167.455, 0.15, None),
        (29.244, 5.87, (1.43875, 94.7)),
        (-25.744, 0.15, None),
        (31.191, 6.27, (1.497, 81.5)),  # 25
        (-27.179, d26, None),
        (29.696, 0.75, (1.72916, 54.7)),
        (17.581, d28, None),
        (-23.901, 1.5, (1.854, 40.4)),
        (280.595, 0.26, None),  # 30
        (36.229, 2.49, (1.72825, 28.5)),
        (118.225, d32, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
