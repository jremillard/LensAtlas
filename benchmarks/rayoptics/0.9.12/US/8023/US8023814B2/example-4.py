"""US8023814B2/example-4: zoom lens, 18 elements, 14.502 to 135.304 mm, f/4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.5015, 4.00344, 39.8346, 0.6873, 2.7417, 18.4749, 9.4746, 2.801666),
    2: (44.3144, 5.40547, None, 22.4396, 3.0466, 8.8416, 27.602, 2.829176),
    3: (135.3042, 5.99782, None, 41.7186, 6.0472, 2.7452, 40.4546, 2.850195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.910525, 2.71853e-05, -1.17499e-08, -8.46191e-10, 5.58176e-12, -1.05149e-14),
    13: (0.0, -3.9192e-05, 1.79159e-06, -3.13204e-08, 1.39427e-10, 2.21441e-12),
    14: (0.272517, -4.45295e-05, 2.19143e-06, -5.22877e-08, 5.16656e-10, -5.67168e-14),
    16: (0.0, -1.12941e-05, 1.40911e-07, -2.71164e-09, -7.19359e-11, -5.77241e-15),
    17: (0.0, 2.44934e-05, -3.84036e-08, 1.18226e-09, -1.10332e-10, 5.60567e-15),
    22: (0.0, 1.8182e-05, -5.77336e-08, 6.49279e-09, -6.93404e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.1847, 1.5089, (1.84666, 23.8)),  # 1
        (50.5972, 7.1414, (1.497, 81.6)),
        (-966.4641, 0.15, None),
        (47.4152, 5.2193, (1.713, 53.9)),
        (147.109, d5, None),  # 5
        (76.0695, 0.1, (1.51358, 51.6)),
        (53.6859, 1.1, (1.883, 40.8)),
        (11.8933, 6.3089, None),
        (-20.0913, 0.8299, (1.883, 40.8)),
        (-51.3942, 0.8698, None),  # 10
        (31.4382, 3.3961, (1.94595, 18)),
        (-51.924, d12, None),
        (-19.6722, 1.2003, (1.8047, 41)),
        (130.0376, d14, None),
        (0.0, 0.8451, None),  # 15: stop
        (23.6597, 3.086, (1.6935, 53.2)),
        (-55.5562, 2.5262, None),
        (15.0755, 3.2502, (1.713, 53.9)),
        (-200.6028, 0.8102, (2.00069, 25.5)),
        (15.26, 1.9152, None),  # 20
        (31.2838, 5.8951, (1.59201, 67)),
        (-20.3831, 0.8997, None),
        (88.6424, 2.9697, (1.80518, 25.5)),
        (-13.7543, 0.8, (1.83481, 42.7)),
        (16.6523, 2.3454, None),  # 25
        (23.285, 4.1895, (1.497, 81.6)),
        (-14.9904, 0.8, (1.83481, 42.7)),
        (-57.7381, 1.345, None),
        (-14.1572, 0.8, (1.72916, 54.7)),
        (-26.5994, 0.1211, None),  # 30
        (32.2174, 3.1604, (1.5168, 64.2)),
        (-82.248, d32, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d34, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
