"""US8830597B2/example-3: zoom lens, 13 elements, 2.6 to 64.79 mm, f/1.85 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (2.6, 1.85, 36.33, 0.56, 24.74, 6.57, 0.97, 6.81),
    2: (20.51, 3.07, 6.26, 18.45, 6.85, 0.95, 5.25, 8.15),
    3: (64.79, 3.5, 1.99, 24.74, 0.57, 0.99, 5.07, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-0.315922, -9.19978e-05, 3.609e-07, 6.56282e-09, 4.26809e-10, -7.62147e-11),
    16: (-9.79463, 1.37361e-04, 3.10899e-07, 3.75177e-09, -4.85642e-10, -6.89459e-11),
    21: (649081.0, -6.20723e-05, 2.40292e-05, -8.53404e-07, -1.57777e-07, 0.0),
    22: (-0.397997, 1.04662e-04, 1.91884e-05, -1.34853e-06, 5.06561e-07, -8.45556e-08),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.991, 1.2, (1.85478, 24.8)),  # 1
        (23.239, 4.0, (1.63854, 55.4)),
        (1347.216, 0.15, None),
        (28.018, 2.5, (1.804, 46.6)),
        (128.365, d5, None),  # 5
        (4563.454, 0.8, (1.883, 40.8)),
        (6.33, 1.9, None),
        (118.048, 0.6, (1.83481, 42.7)),
        (11.659, 1.2, None),
        (-18.905, 0.6, (1.804, 46.6)),  # 10
        (134.353, 0.3, None),
        (16.494, 2.0, (1.95906, 17.5)),
        (-316.248, d13, None),
        (0.0, d14, None),  # 14: stop
        (9.901, 2.8, (1.55332, 71.7)),  # 15
        (-21.07, 2.6, None),
        (13.882, 0.6, (2.00069, 25.5)),
        (7.609, 0.5, None),
        (9.354, 2.5, (1.497, 81.5)),
        (-11.963, d20, None),  # 20
        (-2325.097, 0.6, (1.55332, 71.7)),
        (6.609, d22, None),
        (7.977, 2.73, (1.59522, 67.7)),
        (-10.769, 0.65, (1.84666, 23.8)),
        (-17.795, 0.5, None),  # 25
        (0.0, 1.78, (1.544, 60)),
        (0.0, 1.35, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
