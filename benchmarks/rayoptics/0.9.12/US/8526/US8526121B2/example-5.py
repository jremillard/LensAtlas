"""US8526121B2/example-5: zoom lens, 14 elements, 3.35 to 37.88 mm, f/1.85 to 3.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d18, d24, d27
    1: (3.35, 1.85, 42.12, 0.5, 32.1, 11.77, 2.32, 3.97),
    2: (20.17, 3.07, 8.54, 22.47, 10.13, 2.62, 13.35, 2.1),
    3: (37.88, 3.5, 4.57, 30.32, 2.28, 4.88, 11.93, 1.25),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -6.81331e-05, -3.65398e-07, 1.91682e-08),
    13: (0.0, -1.3961e-04, 0.0, 0.0),
    19: (0.011557, -6.40872e-05, -6.72903e-08, -2.87431e-09),
    20: (0.0, 7.35012e-05, -3.75867e-08, 0.0),
    23: (0.774399, 4.93278e-05, 0.0, 0.0),
    24: (0.0, 1.22558e-05, -5.51779e-07, 0.0),
    25: (0.0, -1.01364e-03, -1.09648e-05, -2.42048e-07),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-45.656, 0.9, (2.0006, 25.5)),  # 1
        (45.594, 1.13, None),
        (50.301, 4.21, (1.52679, 75)),
        (-47.611, 0.18, None),
        (2172.727, 0.55, (1.85258, 22.8)),  # 5
        (90.235, 3.55, (1.99334, 26)),
        (-76.694, 0.18, None),
        (52.391, 2.87, (1.883, 40.8)),
        (-147.508, d9, None),
        (228.099, 0.7, (1.91554, 28.7)),  # 10
        (7.638, 3.75, None),
        (-11.76, 1.0, (1.883, 40.8)),
        (-66.035, 0.86, None),
        (-39.761, 0.6, (1.5773, 40.1)),
        (-195.558, 1.03, None),  # 15
        (2922.226, 2.01, (2.0006, 25.5)),
        (-15.808, d17, None),
        (0.0, d18, None),  # 18: stop
        (11.037, 3.89, (1.55332, 71.7)),
        (-32.257, 8.55, None),  # 20
        (-495.353, 0.23, (1.79143, 21.6)),
        (6.397, 0.95, None),
        (9.687, 3.45, (1.72685, 54.8)),
        (-100.0, d24, None),
        (-66.101, 3.89, (1.80205, 46.4)),  # 25
        (-5.051, 1.1, (1.77529, 22.2)),
        (-7.71, d27, None),
        (0.0, 0.5, (1.5168, 64.2)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl / 1.5168
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
