"""US8964302B2/example-7: zoom lens, 13 elements, 4.368 to 20.984 mm, f/3.87 to 5.8. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21
    1: (4.368, 3.866, 43.05, 0.359, 7.463, 10.0, 3.407),
    2: (9.574, 4.294, None, 4.969, 2.853, 6.507, 6.9),
    3: (20.984, 5.8, None, 7.522, 0.3, 2.0, 11.407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.0732e-05, 1.183e-07, 4.6125e-08, -3.2493e-10),
    8: (0.0, -3.8247e-05, 6.5393e-07, 2.0848e-08, 4.6391e-11),
    9: (0.0, 2.1874e-04, -1.6383e-05, 1.237e-06, 4.0204e-08),
    10: (0.0, -7.0155e-04, -3.9893e-05, 2.4528e-06, 1.7584e-07),
    14: (0.0, 7.2264e-05, -7.7639e-05, 1.3825e-05, -8.1474e-07),
    15: (0.0, 2.6138e-04, -7.4701e-05, 1.3628e-05, -8.2796e-07),
    17: (0.0, 1.917e-04, 4.1483e-06, 3.004e-07, 4.365e-09),
    21: (0.0, 1.406e-03, 3.5662e-05, -9.398e-07, 2.0156e-07),
    24: (0.0, -1.3448e-04, -3.128e-05, 1.9014e-06, -6.303e-08),
    27: (0.0, 3.9939e-04, -2.6108e-05, 1.8907e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.974, 0.5, (2.00069, 25.46)),  # 1
        (8.715, 1.889, None),
        (0.0, 7.6, (2.001, 29.13)),
        (0.0, 0.1, None),
        (18.943, 2.021, (1.61881, 63.85)),  # 5
        (-24.261, 0.1, None),
        (24.076, 1.741, (1.72903, 54.04)),
        (-30.54, d8, None),
        (-13.97, 0.5, (1.88202, 37.22)),
        (6.0, 0.766, None),  # 10
        (-12.404, 0.4, (1.91082, 35.25)),
        (9.891, 1.176, (1.94595, 17.98)),
        (-20.677, d13, None),
        (11.671, 1.133, (1.59201, 67.02)),
        (-26.983, 0.2, None),  # 15
        (0.0, d16, None),  # 16: stop
        (7.202, 1.947, (1.72903, 54.04)),
        (-149.117, 0.4, (1.84666, 23.78)),
        (12.34, 0.5, None),
        (10.346, 1.5, (1.497, 81.61)),  # 20
        (-160.93, d21, None),
        (-11.662, 0.5, (2.0033, 28.27)),
        (13.896, 1.401, None),
        (45.174, 1.779, (1.52559, 56.46)),
        (-9.67, 2.3, None),  # 25
        (14.908, 2.278, (1.51633, 64.14)),
        (-17.442, 1.4, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 30
        (0.0, 0.34, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
