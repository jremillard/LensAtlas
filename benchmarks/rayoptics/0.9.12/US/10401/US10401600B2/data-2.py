"""US10401600B2/data-2: zoom lens, 22 elements, 7.9 to 168.33 mm, f/1.86 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d11, d13, d18, d21, d25
    1: (7.9, 1.86, 34.84, 0.72, 5.72, 54.54, 6.66, 2.05),
    2: (16.92, 1.86, 18.01, 21.59, 8.39, 17.79, 11.67, 10.24),
    3: (33.54, 1.87, 9.31, 36.2, 7.81, 7.45, 12.92, 5.32),
    4: (115.33, 1.87, 2.73, 49.82, 9.1, 3.03, 6.54, 1.21),
    5: (168.33, 2.7, 1.87, 51.71, 9.7, 5.51, 1.45, 1.33),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (230.99, -1.9128e-05, 2.95863e-05, -1.16899e-06, -4.64618e-08, 3.34282e-09, -1.05729e-09, 4.94284e-10, -5.094e-11, 1.32165e-12, 2.06461e-14),
}  # fmt: skip


def rows(d11, d13, d18, d21, d25):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-357.723, 2.3, (1.72047, 34.7)),  # 1
        (124.535, 2.63, None),
        (188.541, 2.3, (1.7552, 27.5)),
        (105.799, 10.87, (1.43875, 94.9)),
        (-206.903, 0.4, None),  # 5
        (136.932, 6.75, (1.43387, 95.1)),
        (-719.54, 6.21, None),
        (115.039, 8.39, (1.5924, 68.3)),
        (-383.737, 0.15, None),
        (65.62, 6.55, (1.755, 52.3)),  # 10
        (172.249, d11, None),
        (-204.554, 1.0, (1.883, 40.8)),
        (14.499, d13, None),
        (-36.637, 5.36, (1.80809, 22.8)),
        (-14.294, 0.75, (1.883, 40.8)),  # 15
        (53.88, 0.18, None),
        (37.303, 4.08, (1.6668, 33)),
        (-43.609, d18, None),
        (-34.572, 0.75, (1.7432, 49.3)),
        (33.356, 2.82, (1.84649, 23.9)),  # 20
        (225.957, d21, None),
        (-590.037, 3.24, (1.65844, 50.9)),
        (-42.334, 0.15, None),
        (86.59, 3.33, (1.51823, 58.9)),
        (-152.475, d25, None),  # 25
        (0.0, 1.3, None),  # 26: stop
        (35.956, 6.93, (1.497, 81.5)),
        (-49.256, 1.0, (1.883, 40.8)),
        (159.092, 36.6, None),
        (43.911, 5.49, (1.48749, 70.2)),  # 30
        (-64.723, 0.91, None),
        (-395.258, 1.0, (1.83489, 42.6)),
        (24.075, 6.1, (1.48749, 70.2)),
        (-75.619, 0.15, None),
        (46.271, 6.12, (1.51633, 64.1)),  # 35
        (-29.306, 1.0, (1.883, 40.8)),
        (110.271, 0.34, None),
        (42.112, 5.3, (1.57501, 41.5)),
        (-61.592, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 40
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 4.38, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
