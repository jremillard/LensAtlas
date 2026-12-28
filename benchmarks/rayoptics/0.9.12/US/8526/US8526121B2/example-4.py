"""US8526121B2/example-4: zoom lens, 14 elements, 4.22 to 41.24 mm, f/1.85 to 3.5. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d27
    1: (4.22, 1.85, 35.66, 0.5, 29.36, 9.13, 9.64),
    2: (17.48, 3.07, 9.83, 20.07, 9.79, 3.68, 15.08),
    3: (41.24, 3.5, 4.2, 27.04, 2.82, 4.08, 14.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.114265, -4.17527e-05, -1.37092e-07, -4.85474e-09),
    23: (-0.976842, -6.57267e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d24, d27):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-72.176, 1.35, (1.767, 30.6)),  # 1
        (49.925, 3.17, None),
        (533.858, 3.27, (1.71756, 55.1)),
        (-74.913, 0.18, None),
        (49.996, 1.35, (1.54745, 43.1)),  # 5
        (29.995, 5.94, (1.48749, 70.4)),
        (-112.011, 0.18, None),
        (32.296, 4.02, (1.72916, 54.7)),
        (714.717, d9, None),
        (41.271, 0.7, (1.71142, 55.3)),  # 10
        (6.512, 3.07, None),
        (-122.871, 0.6, (1.92286, 18.9)),
        (-55.4, 0.6, None),
        (-23.643, 0.6, (1.72916, 54.7)),
        (17.051, 0.54, None),  # 15
        (11.776, 1.69, (1.92286, 18.9)),
        (23.221, d17, None),
        (0.0, 2.15, None),  # 18: stop
        (11.229, 2.8, (1.58313, 59.4)),
        (-1000.0, 2.62, None),  # 20
        (24.582, 0.6, (1.84666, 23.9)),
        (12.0, 0.6, None),
        (22.519, 2.01, (1.58313, 59.4)),
        (-500.0, d24, None),
        (14.491, 3.23, (1.51633, 64.1)),  # 25
        (-10.716, 0.6, (1.84666, 23.9)),
        (-20.786, d27, None),
        (0.0, 0.5, (1.51633, 64.1)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl / 1.51633
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
