"""US11513313B2/example-5: zoom lens, 18 elements, 26.96 to 59.03 mm, f/2.05 to 2.06. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d29, d32
    1: (26.96, 2.05, 38.75, 4.84, 16.11, 5.83, 1.45, 26.37),
    2: (38.38, 2.05, 29.41, 15.74, 8.89, 2.61, 1.57, 32.98),
    3: (59.03, 2.06, 20.13, 29.53, 2.4, 0.98, 1.48, 40.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.33975e-06, -4.16853e-09, 1.2095e-11, -2.07542e-14, 2.33792e-17),
    13: (0.0, -1.42782e-06, -2.17995e-09, -3.8825e-12, 2.49763e-14, -4.87268e-17),
    18: (0.0, 2.64561e-06, -1.91946e-09, -2.0552e-12, 3.81185e-15, -1.75514e-18),
    28: (0.0, -4.42649e-05, 1.28218e-07, -2.04999e-10, -1.48969e-13, 7.20523e-16),
    29: (0.0, -3.1015e-05, 1.57698e-07, -2.81303e-10, 1.78277e-13, 1.99011e-16),
}  # fmt: skip


def rows(d5, d13, d21, d29, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (155.037, 2.1, (1.8081, 22.8)),  # 1
        (70.116, 9.2, (1.72916, 54.7)),
        (195.501, 0.15, None),
        (57.008, 8.42, (1.7725, 49.6)),
        (142.617, d5, None),  # 5
        (214.923, 1.5, (1.85135, 40.1)),
        (21.096, 9.92, None),
        (-47.358, 0.9, (1.76385, 48.5)),
        (25.32, 8.34, (1.85478, 24.8)),
        (-50.621, 2.34, None),  # 10
        (-29.869, 5.59, (1.51742, 52.4)),
        (-18.475, 1.2, (1.883, 40.8)),
        (-41.822, d13, None),
        (0.0, 0.3, None),  # 14: stop
        (66.026, 4.12, (1.72916, 54.7)),  # 15
        (364.26, 0.15, None),
        (45.771, 9.76, (1.804, 46.6)),
        (-76.427, 3.63, None),
        (-51.795, 1.5, (1.738, 32.3)),
        (27.337, 8.48, (1.497, 81.5)),  # 20
        (627.17, d21, None),
        (39.19, 7.32, (1.43875, 94.7)),
        (-169.944, 0.15, None),
        (35.976, 7.09, (1.59522, 67.7)),
        (-105.493, 0.3, None),  # 25
        (87.336, 1.1, (1.69895, 30.1)),
        (30.956, 5.54, None),
        (-979.971, 2.0, (1.854, 40.4)),
        (60.597, d29, None),
        (58.679, 1.2, (1.48749, 70.2)),  # 30
        (36.321, 5.66, (1.85025, 30.1)),
        (171.275, d32, None),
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
