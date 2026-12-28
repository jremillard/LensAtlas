"""US10215972B2/data-4: zoom lens, 13 elements, 11.33 to 21.84 mm, f/4.1 to 5.72. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d17, d20, d23
    1: (11.33, 4.1, 50.33, 16.99, 1.3, 6.91, 9.0),
    2: (15.16, 4.65, 42.03, 9.16, 1.58, 6.62, 14.02),
    3: (21.84, 5.72, 32.02, 2.09, 1.98, 6.23, 22.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.03598e-05, -8.29581e-08, 8.88357e-11, 3.29148e-14),
    2: (-0.921567, 9.0516e-05, 5.39728e-08, 6.59217e-09, -4.28049e-11),
    17: (0.0, 7.8297e-05, 1.64788e-07, 3.15159e-08, -2.78476e-10),
}  # fmt: skip


def rows(d6, d17, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.324, 2.0, (1.58313, 59.4)),  # 1
        (9.525, 8.69, None),
        (-59.0, 1.2, (1.72916, 54.7)),
        (15.0, 3.05, None),
        (23.0, 4.3, (1.91082, 35.3)),  # 5
        (0.0, d6, None),
        (-600.0, 2.8, (1.48749, 70.2)),
        (-30.0, 5.01, None),
        (0.0, 0.4, None),  # 9: stop
        (10.803, 3.42, (1.58144, 40.8)),  # 10
        (-17.862, 0.8, (1.883, 40.8)),
        (13.424, 1.48, None),
        (10.35, 5.03, (1.497, 81.5)),
        (-18.253, 1.48, None),
        (32.518, 3.47, (1.48749, 70.2)),  # 15
        (-7.42, 1.0, (1.85135, 40.1)),
        (-32.761, d17, None),
        (-615.834, 1.67, (1.8081, 22.8)),
        (-34.549, 0.6, (1.738, 32.3)),
        (23.722, d20, None),  # 20
        (53.222, 6.63, (1.5927, 35.3)),
        (-12.252, 1.2, (1.83481, 42.7)),
        (-52.965, d23, None),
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
