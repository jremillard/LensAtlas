"""US8908273B2/example-2: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. RayOptics 0.9.12.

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
    1: (16.48, 2.884, 54.0, 27.37, 4.87, 3.17, 12.5, 38.505148),
    2: (24.0, 2.884, None, 11.19, 5.37, 6.9, 5.81, 48.857929),
    3: (33.95, 2.884, None, 1.59, 5.72, 9.74, 0.3, 64.042401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.296e-06, 3.898e-09, -2.279e-12, -3.793e-15, 4.018e-18),
    2: (-0.795, 7.276e-06, -6.558e-09, 9.77e-11, 0.0, 0.0),
    7: (-24.978, 9.573e-06, -2.997e-08, 3.432e-11, 0.0, 0.0),
    18: (3.325, -3.108e-06, -3.879e-09, -1.171e-11, 3.651e-14, 0.0),
    31: (3.972, 1.066e-05, 9.92e-09, -5.022e-12, 1.113e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.943, 3.0, (1.7669, 46.85)),  # 1
        (14.571, 12.74, None),
        (-116.435, 1.55, (1.883, 40.76)),
        (155.379, 2.28, None),
        (-103.837, 1.5, (1.60972, 53.12)),  # 5
        (71.864, 0.2, (1.55389, 38.09)),
        (64.903, 1.0, None),
        (61.824, 5.28, (1.69694, 28.43)),
        (-82.7, d9, None),
        (57.224, 1.05, (1.84666, 23.78)),  # 10
        (25.769, 5.16, (1.61699, 43.08)),
        (-104.954, d12, None),
        (45.674, 4.89, (1.55319, 49.96)),
        (-82.7, d14, None),
        (0.0, 1.54, None),  # 15: stop
        (-137.172, 2.14, (1.84666, 23.78)),
        (-44.7, 1.0, (1.87656, 36.33)),
        (46.002, 4.67, None),
        (-27.961, 0.8, (1.883, 40.76)),
        (-90.721, 0.15, None),  # 20
        (124.583, 4.3, (1.84666, 23.78)),
        (-50.211, d22, None),
        (31.982, 8.14, (1.49782, 82.51)),
        (-36.308, 1.1, (1.85275, 41.53)),
        (459.166, 0.05, None),  # 25
        (52.795, 5.92, (1.49782, 82.51)),
        (-53.353, 0.15, None),
        (48.593, 1.1, (1.883, 40.76)),
        (20.995, 11.59, (1.49782, 82.51)),
        (-41.053, 1.6, (1.883, 40.76)),  # 30
        (-97.91, d31, None),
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
