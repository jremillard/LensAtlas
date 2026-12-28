"""US7623306B2/example-2: zoom lens, 9 elements, 5.12 to 49.14 mm, f/3.3 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.12, 3.3, 39.92, 0.3, 15.57, 1.72, 4.89),
    2: (8.9, 4.46, 23.865, 3.4, 11.92, 8.54, 3.73),
    3: (15.88, 5.52, 13.65, 8.75, 8.99, 13.49, 3.06),
    4: (27.7, 6.23, 8.04, 13.81, 5.99, 16.59, 3.11),
    5: (49.14, 6.0, 4.54, 18.86, 1.48, 15.72, 3.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.88614e-06, -1.28397e-08, 1.38079e-10, -8.10609e-13),
    4: (0.0, -1.03099e-04, -1.36657e-07, 2.9264e-08, -3.65204e-10),
    5: (0.023, 7.2611e-05, -2.75668e-06, 3.09987e-07, -1.63736e-08),
    8: (0.063, -3.13e-04, -2.92989e-06, 1.78401e-07, 0.0),
    10: (0.0, -4.61273e-04, 5.42473e-06, -4.5329e-07, 2.94654e-07),
    11: (0.0, 1.00343e-03, 4.2836e-05, -1.89374e-06, 8.23287e-07),
    15: (0.149, 2.11614e-05, 2.04085e-06, -5.91451e-07, 1.16248e-08),
    16: (0.029, 5.23199e-05, -5.01045e-06, -3.86855e-07, 9.37526e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.303, 0.6, (1.94595, 17.98)),  # 1
        (20.237, 3.76, (1.59201, 67.02)),
        (-82.436, d3, None),
        (-219.74, 0.8, (1.85135, 40.1)),
        (7.141, 2.53, None),  # 5
        (-47.821, 1.82, (1.94595, 17.98)),
        (-12.245, 0.7, (1.77377, 47.17)),
        (919.839, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.768, 2.63, (1.59201, 67.02)),  # 10
        (-24.563, 0.1, None),
        (8.337, 1.59, (1.497, 81.54)),
        (-10.981, 0.42, (1.62004, 36.26)),
        (3.43, d14, None),
        (21.48, 2.76, (1.58313, 59.38)),  # 15
        (-15.083, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
