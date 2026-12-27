"""US9625686B2/example-5: zoom lens, 16 elements, 10.3 to 97 mm, f/3.5 to 5.59. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d29
    1: (10.3, 3.5, 39.86, 2.329, 19.776, 4.905, 13.31367),
    2: (50.0, 5.2, None, 33.14, 5.702, 2.3, 35.576714),
    3: (97.0, 5.59, None, 44.235, 2.4, 2.341, 42.87654),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.18e-05, -7.24e-08, 6.9e-10, 5.95e-12),
    25: (0.0, -6.37e-05, 4.69e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.433, 1.6, (2.000942, 28.06)),  # 1
        (56.973, 5.569, (1.49782, 82.51)),
        (-262.775, 0.1, None),
        (50.394, 4.472, (1.757194, 52.03)),
        (230.587, d5, None),  # 5
        (60.994, 1.2, (1.874937, 35.34)),
        (8.965, 3.574, None),
        (-18.928, 1.2, (1.882997, 40.76)),
        (40.75, 0.1, None),
        (20.638, 3.681, (1.831265, 21.76)),  # 10
        (-16.433, 0.539, None),
        (-12.501, 1.2, (1.882997, 40.76)),
        (-37.209, d13, None),
        (22.437, 2.755, (1.747287, 52.75)),
        (-40.608, 0.5, None),  # 15
        (0.0, 1.6, None),  # 16: stop
        (14.529, 3.193, (1.49782, 82.51)),
        (-21.393, 1.2, (1.959603, 22.45)),
        (-244.27, 2.04, None),
        (-109.243, 1.2, (1.882997, 40.76)),  # 20
        (11.581, 2.339, (1.964773, 29.62)),
        (31.145, 1.462, None),
        (-57.166, 1.0, (1.875553, 35.71)),
        (96.176, d24, None),
        (19.938, 3.197, (1.59319, 67.9)),  # 25
        (-24.778, 0.1, None),
        (-825.81, 3.984, (1.614364, 38.61)),
        (-8.826, 1.2, (1.891733, 39.34)),
        (-44.568, d29, None),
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
