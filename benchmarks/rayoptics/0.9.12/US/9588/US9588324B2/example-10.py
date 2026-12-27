"""US9588324B2/example-10: zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d18, d22
    1: (12.4, 1.8, 45.885, 0.5, 4.09, 8.58, 6.18, 0.5),
    2: (21.04, 2.2, None, 8.82, 3.9, 4.32, 3.84, 7.72),
    3: (35.71, 2.42, None, 12.44, 3.5, 0.85, 1.04, 20.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 6.55986e-06, -8.11138e-09, -4.75807e-11),
    5: (0.0, -5.19027e-06, 4.10342e-08, 0.0),
    9: (0.0, 1.81775e-05, 8.44383e-08, 0.0),
    12: (0.0, -1.23181e-05, 3.2005e-08, -9.59551e-12),
    13: (0.0, 3.06649e-05, -3.23801e-08, 0.0),
    17: (0.0, -1.31977e-05, -9.89665e-08, 0.0),
    18: (0.0, 1.01527e-04, -8.28177e-08, 2.6768e-09),
    22: (0.0, -3.40514e-05, 8.3522e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.843, 1.2, (1.92286, 20.88)),  # 1
        (27.649, 6.73, (1.72916, 54.68)),
        (224.046, d3, None),
        (102.187, 0.7, (1.85135, 40.1)),
        (11.666, 5.31, None),  # 5
        (557.012, 0.7, (1.85135, 40.1)),
        (19.42, 2.94, (1.94595, 17.98)),
        (-479.574, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-32.293, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (19.204, 6.9, (1.7432, 49.34)),
        (-35.869, 1.61, None),
        (29.056, 6.22, (1.61772, 49.81)),
        (-15.477, 0.7, (1.92286, 20.88)),  # 15
        (64.476, 3.2, None),
        (124.43, 4.11, (1.53071, 55.69)),
        (-18.09, d18, None),
        (-46.065, 3.5, (1.92286, 20.88)),
        (-20.92, 2.98, None),  # 20
        (-17.617, 0.8, (1.85135, 40.1)),
        (2147.238, d22, None),
        (0.0, 4.0, (1.51633, 64.14)),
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
