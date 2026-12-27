"""US8908273B2/example-4: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d12, d14, d22, d31
    1: (16.48, 2.884, 54.0, 27.36, 5.02, 3.17, 12.5, 38.536359),
    2: (24.0, 2.884, None, 11.18, 5.4, 6.73, 5.72, 49.042187),
    3: (33.95, 2.884, None, 1.63, 5.73, 9.47, 0.15, 64.260556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.651e-06, 3.597e-09, -1.035e-12, -4.251e-15, 3.834e-18),
    2: (-0.82, 5.946e-06, -6.965e-09, 8.384e-11, 0.0, 0.0),
    7: (-29.387, 1.15e-05, -2.848e-08, 3.562e-11, 0.0, 0.0),
    22: (-0.284, 3.171e-07, 4.652e-10, -1.605e-12, 1.111e-14, 0.0),
    31: (3.852, 1.066e-05, 9.341e-09, -1.234e-13, 9.226e-14, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.854, 3.0, (1.7669, 46.85)),  # 1
        (14.895, 12.52, None),
        (-119.197, 1.55, (1.883, 40.76)),
        (153.8, 2.37, None),
        (-99.957, 1.5, (1.58117, 55.8)),  # 5
        (70.459, 0.2, (1.55389, 38.09)),
        (70.337, 1.0, None),
        (58.073, 5.12, (1.6987, 28.35)),
        (-102.834, d9, None),
        (60.699, 1.05, (1.84666, 23.78)),  # 10
        (26.752, 5.02, (1.61593, 42)),
        (-96.705, d12, None),
        (44.671, 4.86, (1.5542, 52.03)),
        (-85.562, d14, None),
        (0.0, 1.69, None),  # 15: stop
        (-107.454, 2.32, (1.834, 24.05)),
        (-45.271, 1.0, (1.87834, 37.97)),
        (48.988, 4.58, None),
        (-27.883, 0.8, (1.88105, 40.81)),
        (-84.274, 0.15, None),  # 20
        (137.079, 4.27, (1.84666, 23.78)),
        (-48.636, d22, None),
        (32.159, 8.01, (1.49782, 82.51)),
        (-36.284, 1.1, (1.85199, 41.55)),
        (486.061, 0.05, None),  # 25
        (51.543, 6.05, (1.49782, 82.51)),
        (-53.717, 0.15, None),
        (50.562, 1.1, (1.883, 40.76)),
        (21.393, 11.71, (1.49782, 82.51)),
        (-39.794, 1.6, (1.883, 40.76)),  # 30
        (-91.946, d31, None),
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
