"""US8203793B2/example-3: zoom lens, 13 elements, 18.39 to 28.74 mm, f/1.85 to 2.6. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d18, d23
    1: (18.39, 1.85, 33.56, 31.19, 34.95, 0.7, 9.51, 0.65),
    2: (22.02, 2.14, 28.99, 22.28, 31.31, 6.79, 10.36, 6.26),
    3: (28.74, 2.6, 23.0, 12.34, 23.24, 18.32, 8.29, 14.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (4924.37, 1.9139e-05, -4.28805e-08, 7.78323e-11, -1.27206e-13, 0.0),
    8: (0.0, 1.26356e-05, -3.92255e-08, 4.55361e-11, -4.85175e-14, -6.60374e-17),
}  # fmt: skip


def rows(d8, d14, d16, d18, d23):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.475, 2.2, (1.6968, 55.5)),  # 1
        (25.911, 5.55, None),
        (56.069, 1.75, (1.6968, 55.5)),
        (29.986, 5.91, None),
        (290.699, 1.8, (1.65844, 50.9)),  # 5
        (52.903, 3.36, None),
        (1470.281, 3.6, (1.52996, 55.8)),
        (429.394, d8, None),
        (296.06, 5.9, (1.54814, 45.8)),
        (-45.445, 0.15, None),  # 10
        (67.812, 3.55, (1.6727, 32.1)),
        (-527.088, 1.95, None),
        (-67.641, 2.2, (1.65844, 50.9)),
        (-646.266, d14, None),
        (85.211, 2.61, (1.56384, 60.7)),  # 15: stop
        (-68.338, d16, None),
        (30.967, 1.0, (1.72342, 38)),
        (20.99, d18, None),
        (-19.301, 1.35, (1.85945, 25)),
        (93.629, 7.8, (1.497, 81.5)),  # 20
        (-23.365, 0.15, None),
        (142.941, 8.62, (1.48749, 70.2)),
        (-29.507, d23, None),
        (94.707, 3.97, (1.77071, 23)),
        (-176.035, 10.51, None),  # 25
        (0.0, 30.3, (1.51633, 64.1)),
        (0.0, 0.0, None),
        (0.0, 21.0, (1.6968, 55.5)),
        (0.0, 0.25, None),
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
