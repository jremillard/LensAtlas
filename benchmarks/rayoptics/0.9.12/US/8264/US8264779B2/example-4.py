"""US8264779B2/example-4: zoom lens, 19 elements, 7.28 to 141 mm, f/1.85 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d22, d29, d34
    1: (7.28, 1.85, 41.95, 0.98, 37.71, 14.6, 1.27, 5.04, 11.86),
    2: (15.41, 2.7, None, 11.74, 21.02, 11.12, 10.68, 7.79, 9.32),
    3: (141.0, 4.0, None, 49.3, 1.98, 1.95, 1.33, 20.75, 13.92),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.378236, -4.84718e-06, -2.36521e-05, 3.27503e-07, -6.47622e-07, 1.0008e-07, 9.24057e-10, -2.06991e-09, 1.17099e-10, 1.01586e-11, -9.64378e-13),
    16: (-0.611323, 3.32407e-06, 6.6721e-06, 2.23732e-07, -9.87431e-08, 1.8574e-08, -7.63307e-10, -1.24005e-10, 1.03375e-11, 1.18671e-14, -1.74626e-14),
    18: (-9.30122, -1.91273e-06, 2.73588e-05, 7.26764e-07, -2.40327e-07, 1.13335e-08, -5.43808e-10, 1.73854e-10, 1.97497e-12, -9.77429e-13, 1.55877e-14),
    25: (-1.26072, -8.26527e-06, 1.65043e-05, -5.6444e-07, 8.35351e-08, -4.42219e-09, 7.49988e-10, -8.71323e-10, 2.90374e-10, -3.55982e-11, 1.49029e-12),
    30: (1.01663, 1.07705e-05, -3.59004e-06, -2.39973e-07, 4.62769e-09, 9.70039e-09, 1.34026e-10, -1.80292e-10, 1.25828e-12, 2.51508e-12, -1.60867e-13),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.662, 1.7, (2.0033, 28.3)),  # 1
        (55.397, 5.8, (1.43875, 95)),
        (582.889, 0.1, None),
        (78.104, 3.1, (1.43875, 95)),
        (206.725, 0.1, None),  # 5
        (51.396, 4.8, (1.5924, 68.3)),
        (208.025, d7, None),
        (478.061, 0.85, (2.0033, 28.3)),
        (13.4, 6.55, None),
        (-25.196, 2.12, (1.92286, 18.9)),  # 10
        (-15.953, 0.65, (1.741, 52.6)),
        (36.734, 1.13, None),
        (32.976, 2.65, (1.84666, 23.9)),
        (-142.74, d14, None),
        (0.0, d15, None),  # 15: stop
        (15.38, 4.7, (1.83481, 42.7)),
        (132.012, 2.03, None),
        (30.608, 1.0, (2.00069, 25.5)),
        (12.195, 2.09, None),
        (16.7, 0.8, (1.834, 37.2)),  # 20
        (12.814, 4.4, (1.497, 81.5)),
        (-42.932, d22, None),
        (-29.633, 1.0, (1.497, 81.5)),
        (23.636, 0.89, None),
        (83.545, 1.4, (1.94595, 18)),  # 25
        (151.091, 0.81, None),
        (38.964, 3.33, (1.497, 81.5)),
        (-19.042, 0.6, (1.834, 37.2)),
        (-31.119, d29, None),
        (31.116, 1.7, (1.48749, 70.2)),  # 30
        (64.686, 0.77, None),
        (47.335, 3.95, (1.497, 81.5)),
        (-20.349, 0.65, (1.834, 37.2)),
        (-43.932, d34, None),
        (0.0, 2.46, (1.51633, 64.1)),  # 35
        (0.0, 1.69, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
