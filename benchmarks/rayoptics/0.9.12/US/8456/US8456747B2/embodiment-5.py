"""US8456747B2/embodiment-5: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 1.2, 43.08, 5.55),
    2: (16.24, 1.9, 18.71, 19.15, 1.42, 22.96, 7.8),
    3: (32.98, 1.9, 9.47, 31.1, 1.2, 9.7, 9.34),
    4: (56.07, 1.9, 5.6, 37.06, 1.2, 4.59, 8.48),
    5: (136.0, 2.5, 2.32, 42.95, 1.2, 6.18, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (116.812, 2.02208e-05, -4.57379e-08, 4.53466e-10, -1.15909e-12),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-194.185, 2.2, (1.801, 35)),  # 1
        (152.99, 6.44, None),
        (172.1, 2.2, (1.84666, 23.8)),
        (84.231, 13.48, (1.43875, 95)),
        (-159.684, 0.5, None),  # 5
        (145.72, 8.9, (1.43387, 95.1)),
        (-217.779, 5.05, None),
        (94.458, 8.43, (1.72916, 54.7)),
        (-518.506, 0.15, None),
        (57.871, 5.95, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (150.334, 1.0, (1.816, 46.6)),
        (15.519, 5.4, None),
        (-22.956, 2.52, (1.69895, 30.1)),
        (-16.846, 0.75, (1.883, 40.8)),  # 15
        (24.645, d16, None),
        (26.371, 5.62, (1.72825, 28.5)),
        (-16.5, 1.0, None),
        (-13.978, 0.75, (1.816, 46.6)),
        (-28.496, d20, None),  # 20
        (-24.278, 0.75, (1.755, 52.3)),
        (45.791, 2.72, (1.84666, 23.8)),
        (-331.958, d23, None),
        (0.0, 1.34, None),  # 24: stop
        (222.103, 3.87, (1.67003, 47.2)),  # 25
        (-48.105, 0.2, None),
        (80.874, 4.39, (1.48749, 70.2)),
        (-57.98, 0.15, None),
        (106.732, 5.75, (1.50127, 56.5)),
        (-32.205, 1.2, (1.883, 40.8)),  # 30
        (-231.564, 33.0, None),
        (45.733, 5.36, (1.497, 81.5)),
        (-49.736, 0.49, None),
        (-112.288, 1.4, (1.883, 40.8)),
        (21.225, 6.64, (1.50127, 56.5)),  # 35
        (-77.219, 2.12, None),
        (34.413, 8.36, (1.50127, 56.5)),
        (-22.777, 1.4, (1.883, 40.8)),
        (329.893, 1.32, None),
        (76.737, 6.01, (1.51742, 52.4)),  # 40
        (-29.118, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 7.37, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
