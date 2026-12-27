"""US12085700B2/example-4: zoom lens, 12 elements, 15.528 to 33.905 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d19, d23
    1: (15.5281, 4.12286, 55.3379, 30.9559, 0.5539, 6.1245, 16.417935),
    2: (22.9443, 4.11167, None, 13.0941, 0.7541, 6.8905, 24.9417),
    3: (33.9047, 4.12323, None, 1.0, 0.9646, 7.9465, 37.766368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.358267, -9.15352e-06, -3.04869e-08, 5.17656e-11, -5.8373e-14, 0.0),
    4: (-0.681848, 1.18647e-05, 6.02074e-08, -1.64779e-10, 3.41275e-13, -1.18051e-15),
    9: (0.0, -1.59737e-05, 4.22899e-09, -1.12452e-09, 9.6897e-12, -5.21763e-14),
    10: (0.0, -3.92901e-06, -5.04988e-09, -7.84222e-10, 6.21383e-12, -3.81477e-14),
    15: (0.0, -2.6773e-05, -1.61366e-07, 1.37044e-09, -1.70621e-11, 0.0),
    16: (0.0, -2.47175e-05, -3.01029e-07, 1.48213e-09, -2.91517e-11, 0.0),
}  # fmt: skip


def rows(d8, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.8535, 2.5, (1.772, 50)),  # 1
        (17.2952, 4.8859, None),
        (30.1552, 2.6, (1.59349, 67)),
        (17.0441, 13.1202, None),
        (-36.3444, 1.5146, (1.497, 81.6)),  # 5
        (-389.24, 1.104, None),
        (67.8567, 4.1212, (1.90007, 31.6)),
        (-196.54, d8, None),
        (24.3989, 5.7566, (1.67731, 51.2)),
        (-80.5765, 7.0397, None),  # 10
        (0.0, 2.0, None),  # 11: stop
        (51.8517, 0.8, (1.90534, 28.5)),
        (9.903, 4.4765, (1.55032, 75.5)),
        (48.1254, 3.8768, None),
        (35.0593, 3.8425, (1.5225, 62.2)),  # 15
        (-22.7102, d16, None),
        (80.324, 3.9661, (1.94595, 18)),
        (-29.7449, 0.8, (1.91197, 29)),
        (25.9338, d19, None),
        (93.1399, 6.4519, (1.51742, 52.1)),  # 20
        (-20.0027, 0.5733, None),
        (-20.9185, 1.2, (2.001, 29.1)),
        (-48.4755, d23, None),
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
