"""US8736973B2/example-2: zoom lens, 7 elements, 4.9 to 19 mm, f/2.06 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.9, 2.06, 34.76, 14.63, 3.04, 2.27),
    2: (9.63, 4.6, 21.92, 6.02, 9.48, 2.18),
    3: (19.0, 5.7, 11.53, 1.62, 21.98, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -4.96945e-05, 9.80089e-07, -2.93189e-09, 0.0),
    2: (-1.8475, 8.96608e-04, -1.32261e-05, 3.8856e-07, -4.26518e-09),
    6: (0.0666357, -1.78667e-04, 2.32749e-06, 2.74312e-07, 1.90745e-08),
    7: (-713.425, 1.81194e-04, 1.34182e-05, 7.1095e-07, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12734.763, 1.1, (1.84954, 40.1)),  # 1
        (5.371, 2.47, None),
        (10.589, 1.6, (1.92286, 18.9)),
        (23.646, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (6.488, 2.3, (1.7433, 49.3)),
        (272.676, 0.3, None),
        (7.143, 1.75, (1.8061, 40.9)),
        (-29.354, 0.5, (2.00069, 25.5)),
        (4.173, 1.45, None),  # 10
        (12.296, 1.2, (1.83481, 42.7)),
        (95.801, 1.3, None),
        (0.0, d13, None),
        (14.891, 1.7, (1.58313, 59.4)),
        (-35.565, d15, None),  # 15
        (0.0, 0.95, (1.51633, 64.1)),
        (0.0, 1.05, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
