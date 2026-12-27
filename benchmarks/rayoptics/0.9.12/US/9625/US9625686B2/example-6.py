"""US9625686B2/example-6: zoom lens, 15 elements, 10.3 to 97 mm, f/3.5 to 5.63. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d24, d27
    1: (10.3, 3.5, 39.855, 2.328, 19.888, 6.801, 0.1, 13.250299),
    2: (50.0, 5.17, None, 34.196, 5.725, 3.5, 1.265, 33.662768),
    3: (97.0, 5.63, None, 44.867, 2.4, 3.502, 1.411, 41.711562),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.59e-05, -5.02e-08, 1.14e-10, 9.01e-12),
    23: (0.0, -4.32e-05, 2.52e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.0, 1.6, (1.97755, 30.05)),  # 1
        (53.215, 5.87, (1.49782, 82.51)),
        (-301.577, 0.1, None),
        (49.766, 4.706, (1.762484, 51.33)),
        (285.082, d5, None),  # 5
        (55.053, 1.2, (1.875647, 35.77)),
        (8.92, 3.605, None),
        (-18.863, 1.2, (1.882997, 40.76)),
        (38.238, 0.1, None),
        (20.86, 3.659, (1.830156, 21.81)),  # 10
        (-16.64, 0.611, None),
        (-12.286, 1.2, (1.882997, 40.76)),
        (-32.821, d13, None),
        (22.276, 2.832, (1.723962, 54.17)),
        (-39.179, 0.5, None),  # 15
        (0.0, 1.6, None),  # 16: stop
        (14.822, 3.235, (1.49782, 82.51)),
        (-21.4, 1.2, (1.966413, 23.23)),
        (294.782, 2.124, None),
        (-97.585, 1.2, (1.8811, 39.35)),  # 20
        (10.629, 2.457, (1.993396, 28.92)),
        (30.804, d22, None),
        (24.645, 2.816, (1.59319, 67.9)),
        (-36.143, d24, None),
        (-1303.485, 3.95, (1.60281, 40.36)),  # 25
        (-8.782, 1.2, (1.897219, 38.51)),
        (-45.532, d27, None),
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
