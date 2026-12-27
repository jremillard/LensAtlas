"""US11960066B2/example-3: zoom lens, 20 elements, 24.97 to 232.79 mm, f/4.12 to 6.4. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d31, d34
    1: (24.97, 4.12, 41.55, 1.35, 24.6, 8.41, 4.31, 15.11, 12.99),
    2: (85.37, 5.66, None, 33.29, 10.03, 2.97, 4.1, 15.31, 41.24),
    3: (232.79, 6.4, None, 61.98, 2.26, 0.95, 1.33, 18.09, 52.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -1.47986e-05, 4.76484e-08, 0.0, 0.0, 0.0),
    25: (0.0, 2.38781e-05, 3.36467e-08, -1.25459e-10, 1.78308e-12, -5.29676e-15),
}  # fmt: skip


def rows(d5, d12, d23, d28, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.13, 1.85, (2.001, 29.1)),  # 1
        (77.212, 8.0, (1.497, 81.5)),
        (-576.767, 0.15, None),
        (73.139, 6.0, (1.618, 63.4)),
        (640.146, d5, None),  # 5
        (234.39, 1.46, (1.8515, 40.8)),
        (24.687, 4.95, None),
        (-64.697, 1.22, (1.788, 47.4)),
        (26.551, 4.64, (1.89286, 20.4)),
        (-188.141, 1.53, None),  # 10
        (-35.617, 1.13, (1.7725, 49.6)),
        (-122.937, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (26.891, 4.07, (1.762, 40.1)),
        (-1337.44, 0.15, None),  # 15
        (37.497, 4.63, (1.56732, 42.8)),
        (-38.643, 0.82, (1.834, 37.2)),
        (29.821, 2.75, None),
        (33.11, 0.8, (2.00069, 25.5)),
        (17.901, 4.35, (1.72, 43.7)),  # 20
        (-296.974, 2.63, None),
        (-27.276, 0.8, (1.90366, 31.3)),
        (-70.6, d23, None),
        (32.376, 5.72, (1.497, 81.5)),
        (-39.478, 0.15, None),  # 25
        (826.864, 1.4, (1.85478, 24.8)),
        (141.19, 5.28, (1.59282, 68.6)),
        (-31.712, d28, None),
        (83.236, 2.37, (1.6398, 34.5)),
        (-217.841, 1.0, (1.63854, 55.4)),  # 30
        (23.212, d31, None),
        (-46.541, 1.32, (1.7725, 49.6)),
        (79.652, 4.36, (1.84666, 23.8)),
        (-121.577, d34, None),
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
