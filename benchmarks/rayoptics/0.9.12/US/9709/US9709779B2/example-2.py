"""US9709779B2/example-2: zoom lens, 20 elements, 10.303 to 96.993 mm, f/4.12 to 5.81. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d33
    1: (10.3026, 4.12, 40.44283, 2.10606, 19.66416, 4.27874, 3.43763, 14.056796),
    2: (30.0, 5.48, None, 20.13084, 6.24359, 4.97381, 2.74256, 27.805321),
    3: (96.99284, 5.81, None, 40.20889, 1.8, 1.8, 5.91637, 34.115549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (19.0, 9.17458e-05, -6.51986e-07, 2.6989e-09, -1.23751e-11),
    23: (-0.5177, -7.24815e-06, -3.60139e-07, 4.0563e-09, 0.0),
    33: (-21.0, -1.2278e-04, 8.2836e-07, -6.05245e-09, -9.88805e-11),
}  # fmt: skip


def rows(d5, d13, d14, d17, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (145.1831, 1.7, (2.001, 29.14)),  # 1
        (36.639, 8.1, (1.49782, 82.57)),
        (-399.3519, 0.1, None),
        (43.2076, 6.0, (1.883, 40.66)),
        (0.0, d5, None),  # 5
        (436.5967, 0.1, (1.55389, 38.09)),
        (87.0031, 1.1, (1.83481, 42.73)),
        (8.3001, 5.35, None),
        (-12.6073, 1.0, (1.755, 52.34)),
        (-32.7993, 0.8, None),  # 10
        (41.1197, 2.95, (1.80809, 22.74)),
        (-19.6043, 0.9, (1.883, 40.66)),
        (-73.1316, d13, None),
        (0.0, d14, None),  # 14: stop
        (22.3725, 0.9, (1.90265, 35.73)),  # 15
        (12.2299, 3.45, (1.67003, 47.14)),
        (-59.6992, d17, None),
        (13.739, 3.6, (1.49782, 82.57)),
        (-24.8201, 0.9, (2.00069, 25.46)),
        (-270.0138, 2.2, None),  # 20
        (-117.0547, 2.05, (1.84666, 23.8)),
        (-15.985, 1.0, (1.77377, 47.25)),
        (24.175, 2.0836, None),
        (66.3654, 2.8, (1.56883, 56)),
        (-15.4473, 0.1, None),  # 25
        (44.9939, 2.75, (1.51742, 52.2)),
        (-15.2012, 0.9, (1.90366, 31.27)),
        (29.9926, 0.3, None),
        (14.6093, 5.05, (1.6727, 32.19)),
        (-9.1997, 0.9, (2.00069, 25.46)),  # 30
        (-24.3892, 1.4, None),
        (-12.8617, 1.0, (1.85135, 40.1)),
        (-27.4946, d33, None),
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
