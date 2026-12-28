"""US7656590B2/example-1: zoom lens, 7 elements, 7.71 to 22.1 mm, f/2.88 to 5.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (7.71, 2.88, 31.755, 15.26, 1.0, 2.76, 3.76),
    2: (10.35, 3.4, 23.96, 10.54, 5.1, 1.65, 3.13),
    3: (13.4, 3.98, 18.72, 7.33, 7.34, 2.46, 2.66),
    4: (18.19, 4.79, 14.02, 3.74, 10.76, 2.82, 2.49),
    5: (22.1, 5.49, 11.695, 2.18, 12.11, 4.55, 2.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.696, 8.15954e-04, -9.02964e-06, 7.06618e-08, 1.64985e-10),
    2: (-7.816, 5.9379e-04, -1.17684e-05, 0.0, 0.0),
    3: (-418.955, 5.24806e-04, -3.91612e-06, -1.24273e-07, 2.82606e-09),
    5: (0.139, -6.03643e-04, -5.3123e-05, 2.70195e-06, 0.0),
    6: (0.0, 6.99714e-04, -7.25503e-05, 8.68547e-06, -1.54245e-07),
    11: (0.0, -1.32093e-05, -4.00985e-06, 1.5693e-07, -5.79143e-09),
    13: (-0.432, 3.83764e-04, -7.83432e-06, 1.38963e-07, -4.62646e-10),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.981, 0.7, (1.58313, 59.38)),  # 1
        (37.532, 0.7, (1.63494, 23.22)),
        (-210.729, d3, None),
        (0.0, 0.0, None),  # 4: stop
        (4.871, 1.5, (1.83481, 42.71)),  # 5
        (-86.685, 0.15, None),
        (13.016, 1.08, (1.883, 40.76)),
        (457.725, 0.51, (1.80518, 25.42)),
        (3.309, d9, None),
        (50.796, 0.8, (1.52542, 55.78)),  # 10
        (23.127, d11, None),
        (30.869, 2.6, (1.58313, 59.38)),
        (-9.13, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
