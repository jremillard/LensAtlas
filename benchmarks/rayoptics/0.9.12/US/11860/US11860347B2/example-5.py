"""US11860347B2/example-5: zoom lens, 25 elements, 25 to 249.99 mm, f/2.74 to 3.67. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d13, d18, d20, d23, d28
    1: (25.0, 2.74, 30.63, 0.97, 1.15, 50.86, 0.62, 10.77),
    2: (46.91, 2.73, 17.51, 22.43, 1.32, 16.66, 12.41, 11.56),
    3: (75.75, 2.73, 11.06, 35.84, 1.29, 4.72, 15.98, 6.55),
    4: (177.0, 2.74, 4.78, 51.2, 1.57, 2.51, 7.69, 1.39),
    5: (249.99, 3.67, 3.39, 54.61, 1.67, 2.3, 0.95, 4.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-17.2314, -7.41495e-07, 3.15111e-10, -1.37097e-13, 4.45519e-17, -6.96328e-21),
    20: (478.25, -1.21e-05, -8.07839e-09, 6.42059e-12, -1.61016e-13, 1.15068e-16),
    24: (-2.0231, -2.41039e-06, 7.84195e-10, 1.96909e-12, -8.08416e-15, 8.96748e-18),
}  # fmt: skip


def rows(d13, d18, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-157.45, 2.8, (1.74951, 35.3)),  # 1
        (146.589, 1.51, None),
        (148.972, 5.22, (1.95906, 17.5)),
        (304.629, 3.22, None),
        (440.197, 11.46, (1.60311, 60.6)),  # 5
        (-137.797, 6.74, None),
        (145.621, 2.5, (1.84666, 23.8)),
        (79.991, 9.08, (1.43875, 94.7)),
        (366.639, 6.92, None),
        (125.432, 9.93, (1.43387, 95.1)),  # 10
        (-285.452, 0.2, None),
        (70.563, 9.55, (1.59522, 67.7)),
        (398.52, d13, None),
        (121.039, 0.95, (1.755, 52.3)),
        (16.708, 7.42, None),  # 15
        (-31.712, 0.75, (1.43875, 94.9)),
        (80.329, 5.0, (1.8, 29.8)),
        (-26.138, d18, None),
        (-21.573, 1.2, (1.7725, 49.6)),
        (-474.767, d20, None),  # 20
        (-59.822, 4.14, (1.8081, 22.8)),
        (-29.484, 1.1, (1.90525, 35)),
        (-128.97, d23, None),
        (83.013, 5.68, (1.6516, 58.5)),
        (-54.281, 0.18, None),  # 25
        (123.375, 1.1, (1.85478, 24.8)),
        (57.357, 3.86, (1.48749, 70.2)),
        (510.997, d28, None),
        (0.0, 1.97, None),  # 29: stop
        (120.515, 6.66, (1.48749, 70.2)),  # 30
        (-45.964, 1.2, (2.001, 29.1)),
        (133.866, 1.03, None),
        (100.894, 6.29, (1.74, 28.3)),
        (-62.8, 43.83, None),
        (67.027, 7.73, (1.43875, 94.7)),  # 35
        (-68.334, 0.76, None),
        (41.831, 9.32, (1.8081, 22.8)),
        (-50.458, 0.9, (2.001, 29.1)),
        (33.919, 3.94, None),
        (70.93, 8.27, (1.48749, 70.2)),  # 40
        (-25.391, 1.0, (2.001, 29.1)),
        (85.803, 3.04, None),
        (68.284, 8.8, (1.62004, 36.3)),
        (-38.769, 39.45, None),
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
