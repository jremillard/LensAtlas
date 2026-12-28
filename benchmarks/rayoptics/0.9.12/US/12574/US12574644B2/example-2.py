"""US12574644B2/example-2: zoom lens, 16 elements, 20.6 to 82.03 mm, f/4.11 to 4.64. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d22, d26, d30
    1: (20.6, 4.11, 44.38, 0.8, 21.08, 7.82, 3.35, 5.06, 14.78),
    2: (52.77, 4.09, 22.29, 19.39, 5.04, 2.32, 2.9, 9.05, 36.69),
    3: (82.03, 4.64, 14.76, 37.39, 2.14, 1.29, 2.14, 11.35, 48.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.947e-05, -2.54974e-07, 9.97597e-10, -1.52613e-12, -1.00409e-14),
    7: (0.0, 1.60463e-05, -2.92352e-07, 1.28472e-09, -3.70786e-12, -1.13059e-14),
    13: (0.0, 2.72063e-07, 3.02548e-08, -7.67144e-12, 1.34192e-12, 0.0),
    14: (0.0, 8.36246e-06, 5.82577e-08, -1.55421e-10, 2.77914e-12, 0.0),
    21: (0.0, -2.05555e-05, 8.55074e-09, -1.41679e-10, -1.50708e-13, 3.86515e-15),
    22: (0.0, 2.77066e-05, -6.96926e-08, -1.3067e-11, -1.19341e-13, 7.37877e-16),
    25: (0.0, 1.48305e-06, -7.7305e-08, 9.84206e-11, 0.0, 0.0),
    26: (0.0, 4.33661e-06, -2.22586e-08, 2.09339e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.753, 1.0, (1.94595, 18)),  # 1
        (62.759, 6.65, (1.59282, 68.6)),
        (1483.422, d3, None),
        (160.799, 1.3, (1.7725, 49.6)),
        (15.595, 8.57, None),  # 5
        (-67.319, 1.0, (1.76802, 49.2)),
        (-1456.978, 0.2, None),
        (60.664, 4.64, (1.85478, 24.8)),
        (-75.036, 1.68, None),
        (-27.225, 1.08, (1.59282, 68.6)),  # 10
        (-225.584, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (27.735, 4.93, (1.6935, 53.2)),
        (127.51, d14, None),
        (22.391, 1.45, (1.95375, 32.3)),  # 15
        (14.34, 6.14, (1.497, 81.6)),
        (437.447, 1.6, None),
        (-62.617, 2.66, (1.60342, 38)),
        (-25.231, 1.43, (1.85451, 25.2)),
        (-61.683, 0.2, None),  # 20
        (39.92, 6.05, (1.497, 81.5)),
        (-21.398, d22, None),
        (-46.856, 1.94, (1.94595, 18)),
        (-32.539, 1.25, None),
        (-63.238, 1.01, (1.76802, 49.2)),  # 25
        (32.617, d26, None),
        (92.591, 4.3, (1.59349, 67)),
        (298.382, 3.25, None),
        (-42.343, 1.26, (1.8042, 46.5)),
        (-72.656, d30, None),  # 30
        (0.0, 0.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
