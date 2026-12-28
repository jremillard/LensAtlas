"""US11860347B2/example-4: zoom lens, 25 elements, 26.09 to 250.94 mm, f/2.77 to 3.68. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d13, d20, d23, d28
    1: (26.09, 2.77, 29.56, 0.99, 54.15, 0.91, 5.99),
    2: (49.24, 2.78, 16.73, 21.33, 17.22, 14.14, 9.35),
    3: (77.76, 2.77, 10.78, 34.04, 4.53, 18.11, 5.35),
    4: (177.67, 2.77, 4.76, 48.67, 2.21, 8.55, 2.61),
    5: (250.94, 3.68, 3.38, 51.84, 2.01, 0.97, 7.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-15.1267, -6.49448e-07, 2.35413e-10, -9.02147e-14, 2.62134e-17, -3.74536e-21),
    20: (37.202, -9.8302e-06, -4.9586e-09, -2.35672e-11, 5.83243e-14, -2.06036e-16),
    24: (-1.45023, -1.99598e-06, 6.26743e-10, 8.22589e-13, -4.34519e-15, 5.0115e-18),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-167.132, 2.8, (1.74951, 35.3)),  # 1
        (151.086, 1.6, None),
        (154.019, 5.33, (1.95906, 17.5)),
        (330.708, 3.62, None),
        (594.579, 11.14, (1.60311, 60.6)),  # 5
        (-138.092, 8.88, None),
        (154.488, 2.5, (1.84666, 23.8)),
        (80.966, 9.3, (1.43875, 94.7)),
        (496.359, 6.12, None),
        (126.6, 10.01, (1.43387, 95.1)),  # 10
        (-265.687, 0.2, None),
        (67.442, 9.49, (1.59522, 67.7)),
        (335.462, d13, None),
        (155.823, 0.95, (1.755, 52.3)),
        (17.668, 7.56, None),  # 15
        (-31.693, 0.75, (1.497, 81.5)),
        (73.352, 5.8, (1.8, 29.8)),
        (-25.439, 0.94, None),
        (-21.645, 1.2, (1.76385, 48.5)),
        (-261.202, d20, None),  # 20
        (-67.686, 4.15, (1.8081, 22.8)),
        (-32.336, 1.1, (1.90525, 35)),
        (-141.104, d23, None),
        (76.972, 7.29, (1.64, 60.1)),
        (-59.614, 0.19, None),  # 25
        (60.585, 1.1, (1.85478, 24.8)),
        (37.997, 5.41, (1.48749, 70.2)),
        (190.983, d28, None),
        (0.0, 1.93, None),  # 29: stop
        (4778.038, 5.17, (1.48749, 70.2)),  # 30
        (-47.124, 1.2, (2.001, 29.1)),
        (172.264, 0.68, None),
        (102.513, 8.79, (1.72825, 28.5)),
        (-80.224, 37.3, None),
        (82.296, 8.03, (1.43875, 94.7)),  # 35
        (-62.461, 2.21, None),
        (54.191, 8.49, (1.8081, 22.8)),
        (-49.437, 0.9, (1.95375, 32.3)),
        (45.139, 6.45, None),
        (44.839, 8.91, (1.48749, 70.2)),  # 40
        (-32.737, 1.0, (2.001, 29.1)),
        (61.768, 1.88, None),
        (48.657, 7.42, (1.62004, 36.3)),
        (-80.851, 43.74, None),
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
