"""US9823452B2/example-4: zoom lens, 11 elements, 14.28 to 41.16 mm, f/3.5 to 5.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d8, d17, d21
    1: (14.28, 3.5, 40.8, 8.14, 14.03, 7.51, 1.3),
    2: (24.26, 4.0, None, 7.37, 5.67, 6.41, 9.75),
    3: (41.16, 5.3, None, 6.19, 1.0, 4.44, 24.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.29554e-04, -6.46568e-07, 1.33383e-09, 0.0),
    4: (0.0, 1.11794e-04, -7.06399e-07, 4.24412e-10, -1.26386e-12),
    9: (0.0, -1.44277e-05, -8.62921e-08, 1.95201e-10, 0.0),
    10: (0.225, 1.32966e-05, -1.06036e-07, 2.60465e-10, 0.0),
    20: (0.0, 1.25647e-04, -1.17364e-06, 1.2415e-08, 0.0),
    21: (0.0, 6.95078e-05, -1.11626e-06, 6.08212e-09, 0.0),
}  # fmt: skip


def rows(d6, d8, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.337, 1.8, (1.7725, 49.6)),  # 1
        (12.85, 5.0, None),
        (-251.781, 1.5, (1.55332, 71.68)),
        (79.464, 1.0, None),
        (19.094, 2.3, (1.84666, 23.78)),  # 5
        (32.978, d6, None),
        (-17.67, 1.2, (1.816, 46.62)),
        (-28.232, d8, None),
        (19.73, 2.99, (1.72903, 54.04)),
        (-43.582, 1.0, None),  # 10
        (0.0, 1.58, None),  # 11: stop
        (33.023, 4.0, (1.497, 81.54)),
        (-16.554, 3.17, (1.90366, 31.32)),
        (-45.819, 2.57, None),
        (59.459, 1.28, (1.91082, 35.25)),  # 15
        (9.909, 4.37, (1.55332, 71.68)),
        (-240.472, d17, None),
        (93.686, 2.5, (1.84666, 23.78)),
        (-37.462, 3.27, None),
        (-12.07, 1.5, (1.59201, 67.02)),  # 20
        (-201.535, d21, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
