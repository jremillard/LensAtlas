"""US8149516B2/embodiment-5: zoom lens, 33 elements, 7.2 to 133.2 mm, f/1.54 to 1.85. RayOptics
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
STOP = 37

POSITIONS = {  # focal length, F-number, half field, d17, d26, d36, d59
    1: (7.2, 1.54, 37.38, 5.08, 150.47, 2.15, 9.996331),
    2: (31.29, 1.54, 9.97, 79.08, 62.77, 15.84, 10.023066),
    3: (133.2, 1.85, 2.36, 112.22, 4.53, 40.95, 10.005951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.32112e-07, 2.35378e-10, -2.9886e-13, 1.74212e-16),
}  # fmt: skip


def rows(d17, d26, d36, d59):
    """Surfaces 1 to 59: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (335.346, 4.7, (1.7725, 49.6)),  # 1
        (100.786, 37.33, None),
        (-190.279, 4.5, (1.7725, 49.6)),
        (3222.942, 0.15, None),
        (251.152, 10.21, (1.71736, 29.5)),  # 5
        (1141.804, 7.82, None),
        (-1097.861, 15.33, (1.497, 81.5)),
        (-157.636, 0.2, None),
        (16423.763, 4.4, (1.80518, 25.4)),
        (240.582, 13.15, (1.497, 81.5)),  # 10
        (-568.448, 37.36, None),
        (564.34, 17.16, (1.43387, 95.1)),
        (-171.752, 0.15, None),
        (195.384, 12.55, (1.43387, 95.1)),
        (-2522.933, 0.15, None),  # 15
        (126.181, 8.98, (1.618, 63.3)),
        (227.998, d17, None),
        (84.74, 1.5, (1.883, 40.8)),
        (47.202, 6.0, None),
        (-175.089, 1.5, (1.7725, 49.6)),  # 20
        (125.63, 5.65, None),
        (-52.258, 1.5, (1.7725, 49.6)),
        (1040.028, 8.71, (1.80809, 22.8)),
        (-38.455, 0.66, None),
        (-36.242, 1.5, (1.816, 46.6)),  # 25
        (-249.875, d26, None),
        (-758.136, 5.45, (1.618, 63.3)),
        (-99.462, 0.2, None),
        (355.782, 2.5, (1.72047, 34.7)),
        (65.376, 11.59, (1.618, 63.3)),  # 30
        (-144.731, 0.2, None),
        (213.94, 9.07, (1.60311, 60.6)),
        (-87.683, 2.5, (1.84666, 23.9)),
        (-280.74, 0.2, None),
        (128.221, 8.81, (1.62041, 60.3)),  # 35
        (-137.703, d36, None),
        (0.0, 2.76, None),  # 37: stop
        (-90.668, 1.5, (1.72916, 54.7)),
        (40.523, 0.3, (1.69591, 17.7)),
        (26.096, 4.52, (1.84666, 23.8)),  # 40
        (60.971, 5.42, None),
        (-41.764, 1.8, (1.755, 52.3)),
        (39.119, 9.16, (1.84666, 23.8)),
        (-77.547, 24.88, None),
        (-50.834, 1.8, (1.755, 52.3)),  # 45
        (33.589, 11.36, (1.51742, 52.4)),
        (-31.367, 0.2, None),
        (102.206, 1.8, (1.834, 37.2)),
        (27.239, 9.38, (1.48749, 70.2)),
        (-84.802, 0.2, None),  # 50
        (68.486, 7.8, (1.497, 81.5)),
        (-44.315, 0.28, None),
        (-41.2, 1.64, (1.69591, 17.7)),
        (-31.491, 1.8, (1.80518, 25.4)),
        (-201.945, 0.2, None),  # 55
        (141.058, 8.43, (1.48749, 70.2)),
        (-33.561, 5.0, None),
        (0.0, 50.0, (1.51633, 64.2)),
        (0.0, d59, None),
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
    # From surface 57, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[56:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
