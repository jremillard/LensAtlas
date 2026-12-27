"""US8243183B2/example-1: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.55 to 4.99. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d20, d22
    1: (5.07, 3.55, 40.005, 1.05, 8.89, 8.07, 2.79, 2.89),
    2: (11.7, 4.79, None, 6.71, 3.23, 5.24, 6.41, 2.1),
    3: (23.87, 4.99, None, 8.94, 1.0, 0.2, 11.35, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.767, -7.62972e-05, -1.45912e-07, 1.36771e-08, -7.10334e-10),
    6: (-0.001, 6.47167e-05, -3.27416e-07, 3.39234e-08, -9.15762e-10),
    7: (1.685, -1.86967e-04, 1.47855e-05, 5.35537e-07, -4.72659e-08),
    8: (-26.417, -3.24933e-04, 1.05786e-05, 1.45228e-06, -9.89021e-08),
    13: (-0.124, -2.47143e-04, 3.89617e-06, 6.27059e-07, 0.0),
    14: (-2.241, 5.25271e-04, -3.92304e-07, 1.1313e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.036, 0.6, (2.00069, 25.46)),  # 1
        (8.285, 2.8, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (19.721, 2.67, (1.6779, 55.34)),  # 5
        (-11.961, d6, None),
        (-13.348, 0.48, (1.83481, 42.71)),
        (30.127, 0.26, None),
        (236.009, 1.43, (1.92286, 20.88)),
        (-10.916, 0.49, (1.883, 40.76)),  # 10
        (55.545, d11, None),
        (0.0, d12, None),  # 12: stop
        (6.859, 3.1, (1.51633, 64.14)),
        (-15.973, 0.1, None),
        (12.088, 2.8, (1.497, 81.54)),  # 15
        (-7.603, 0.5, (1.7859, 44.2)),
        (-12.027, 0.1, None),
        (15.613, 2.0, (1.76182, 26.52)),
        (-7.144, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-34.162, 1.64, (1.51633, 64.14)),
        (-9.256, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
