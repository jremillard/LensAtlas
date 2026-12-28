"""US10095010B2/embodiment-1: zoom lens, 18 elements, 8.55 to 124.4 mm, f/2.85 to 4.6. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d25, d28
    1: (8.55, 2.85, 37.02, 1.12, 34.47, 14.88, 1.85, 14.82),
    2: (50.26, 4.1, 8.39, 24.36, 11.23, 0.98, 13.96, 16.6),
    3: (124.4, 4.6, 3.41, 34.32, 1.27, 0.96, 15.98, 14.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.18873e-05, -3.42311e-07, 1.67887e-09),
    11: (0.0, -6.53597e-05, -2.82787e-07, 1.83322e-09),
    17: (0.0, -1.69513e-05, -1.67145e-08, -1.47643e-10),
    18: (0.0, 2.01188e-05, -3.66026e-08, 3.38763e-11),
}  # fmt: skip


def rows(d7, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (203.59, 1.73, (1.9165, 31.6)),  # 1
        (46.073, 6.23, (1.497, 81.5)),
        (-338.931, 0.15, None),
        (65.676, 2.89, (1.497, 81.5)),
        (423.518, 0.13, None),  # 5
        (45.557, 3.6, (1.76385, 48.5)),
        (352.111, d7, None),
        (-345.383, 0.86, (1.83481, 42.7)),
        (11.919, 4.7, None),
        (-58.675, 0.95, (1.58313, 59.5)),  # 10
        (26.335, 2.97, None),
        (-17.543, 0.8, (1.497, 81.5)),
        (-47.435, 0.11, None),
        (79.462, 1.78, (1.92286, 18.9)),
        (-64.072, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (17.378, 4.55, (1.58313, 59.5)),
        (-59.245, 3.92, None),
        (-214.092, 0.7, (1.834, 37.2)),
        (19.622, 0.45, None),  # 20
        (26.986, 3.49, (1.437, 95.1)),
        (-27.056, 1.56, None),
        (18.009, 0.58, (1.95375, 32.3)),
        (12.939, 3.98, (1.48749, 70.2)),
        (-71.491, d25, None),  # 25
        (-265.768, 1.62, (1.84666, 23.9)),
        (-18.099, 0.58, (1.7859, 44.2)),
        (18.282, d28, None),
        (87.178, 4.77, (1.48749, 70.2)),
        (-16.724, 0.77, (2.00069, 25.5)),  # 30
        (-33.542, 0.17, None),
        (39.05, 4.13, (1.48749, 70.2)),
        (-31.888, 6.19, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 6.87, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
