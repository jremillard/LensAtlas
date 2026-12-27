"""US9588324B2/example-1: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d18, d24
    1: (12.4, 1.8, 45.89, 0.5, 3.68, 8.89, 2.78, 0.5),
    2: (21.04, 2.2, None, 9.28, 3.93, 4.25, 1.83, 6.39),
    3: (35.71, 2.42, None, 13.03, 3.5, 0.85, 0.5, 17.35),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 5.6183e-06, -2.06924e-09, -8.96929e-11),
    5: (0.0, -1.49512e-06, 1.06534e-07, 0.0),
    9: (0.0, 1.5278e-05, -1.89724e-08, 0.0),
    12: (0.0, -1.91727e-05, 3.66676e-08, -4.14216e-11),
    13: (0.0, 2.03841e-05, -1.51783e-08, 0.0),
    17: (0.0, -5.43835e-05, 8.83477e-08, 0.0),
    18: (0.0, 1.3573e-04, -1.15736e-07, 3.12077e-09),
    21: (0.0, 5.41223e-05, 7.46065e-08, 0.0),
    24: (0.0, -1.75556e-05, 1.53689e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d18, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.936, 1.2, (1.92286, 20.88)),  # 1
        (28.039, 6.83, (1.72916, 54.68)),
        (416.387, d3, None),
        (103.154, 0.7, (1.85135, 40.1)),
        (12.147, 5.28, None),  # 5
        (-372.319, 0.7, (1.85135, 40.1)),
        (18.297, 3.32, (1.94595, 17.98)),
        (-135.983, d8, None),
        (-17.049, 0.7, (1.85135, 40.1)),
        (-36.725, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (18.374, 6.96, (1.7432, 49.34)),
        (-40.462, 1.04, None),
        (39.991, 5.58, (1.58313, 59.38)),
        (-16.954, 0.7, (1.92286, 20.88)),  # 15
        (59.097, 0.5, None),
        (35.19, 6.43, (1.53071, 55.69)),
        (-15.49, d18, None),
        (-43.491, 3.26, (1.92286, 20.88)),
        (-21.422, 0.5, None),  # 20
        (-56.071, 1.7, (1.53071, 55.69)),
        (34.52, 5.37, None),
        (-11.837, 0.8, (1.85135, 40.1)),
        (-22.533, d24, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
