"""US10967794B2/example-6: zoom lens, 9 elements, 2.344 to 2.509 mm, f/5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6
    1: (2.3438, 5.60771, 60.0, 1.8601),
    2: (2.5094, 5.60501, None, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 6.76079e-03, -3.73238e-04, -1.61278e-05, -3.86062e-06, 2.95204e-07, 0.0),
    4: (1.25412, 9.14039e-03, 3.64079e-04, -3.39362e-04, -2.13213e-07, 2.02615e-06, 0.0),
    14: (-12.7119, 1.15476e-04, -1.03669e-03, -2.21666e-04, 1.95387e-05, 1.12181e-05, -3.21579e-06),
    15: (-0.121834, 3.37989e-03, 8.11476e-04, 7.24892e-05, 3.92881e-06, 1.17555e-07, -8.13431e-07),
    16: (-46.1155, 7.25744e-03, -1.39294e-03, 4.99065e-04, -4.53181e-05, 0.0, 0.0),
    17: (24835.4, 2.99111e-02, -2.6672e-03, 1.27313e-03, -1.41195e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.0, 0.7, (1.8042, 46.5)),  # 1
        (8.7757, 0.1, None),
        (7.7679, 1.0, (1.80998, 40.9)),
        (4.6071, 0.7537, None),
        (2.8803, 1.07, (2.1042, 17)),  # 5
        (2.9651, d6, None),
        (-3.3558, 1.0252, (1.92286, 20.9)),
        (-2.8415, 0.1407, None),
        (0.0, 0.3669, None),  # 9: stop
        (1.9068, 0.8569, (1.68893, 31.1)),  # 10
        (-1.2844, 0.005, (1.56732, 42.8)),
        (-1.2844, 0.3443, (2.00272, 19.3)),
        (3.3715, 0.5317, None),
        (14.3846, 1.8022, (2.001, 29.1)),
        (-2.3995, 0.1005, None),  # 15
        (21.9263, 0.7, (2.00272, 19.3)),
        (624.2774, 0.9161, None),
        (0.0, 0.7, (1.5168, 64.2)),
        (0.0, 0.1, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
