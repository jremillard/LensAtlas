"""US11960066B2/example-4: zoom lens, 16 elements, 28.84 to 67.79 mm, f/2.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d20, d23, d25, d29
    1: (28.84, 2.9, 34.71, 1.0, 27.04, 3.47, 15.58, 1.13, 11.36, 12.51),
    2: (46.89, 2.9, None, 13.89, 12.25, 6.93, 9.0, 2.86, 12.4, 20.74),
    3: (67.79, 2.9, None, 24.42, 5.09, 13.04, 1.27, 1.28, 16.19, 27.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -6.72296e-05, 1.9984e-07, -2.01249e-11, -5.49137e-13),
    27: (0.0, -4.73615e-05, 2.37281e-07, -2.89941e-10, 0.0),
}  # fmt: skip


def rows(d3, d10, d18, d20, d23, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.752, 2.1, (1.84666, 23.8)),  # 1
        (51.859, 8.31, (1.6968, 55.5)),
        (-479.946, d3, None),
        (126.411, 1.5, (1.6516, 58.5)),
        (20.764, 7.3, None),  # 5
        (-69.567, 1.3, (1.59282, 68.6)),
        (31.197, 6.27, (1.834, 37.2)),
        (-149.658, 2.35, None),
        (-28.416, 1.3, (1.497, 81.5)),
        (-218.301, d10, None),  # 10
        (68.216, 3.82, (1.497, 81.5)),
        (-122.027, 2.0, None),
        (0.0, 2.0, None),  # 13: stop
        (71.871, 1.25, (1.8061, 40.9)),
        (38.009, 5.48, (1.497, 81.5)),  # 15
        (-126.656, 0.5, None),
        (48.382, 4.76, (1.59282, 68.6)),
        (-116.174, d18, None),
        (-62.029, 1.3, (1.85025, 30.1)),
        (-158.006, d20, None),  # 20
        (36.456, 1.4, (1.83481, 42.7)),
        (19.142, 7.88, (1.59282, 68.6)),
        (-103.001, d23, None),
        (-839.204, 1.3, (1.618, 63.4)),
        (50.474, d25, None),  # 25
        (-55.814, 2.0, (1.5311, 55.9)),
        (297.774, 0.2, None),
        (52.015, 5.49, (1.497, 81.5)),
        (-870.096, d29, None),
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
