"""US8736972B2/table-1: zoom lens, 10 elements, 2.96 to 6.96 mm, f/3.53 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d16, d19
    1: (2.96, 3.53, 54.18, 10.9023, 3.0, 3.82526),
    2: (4.5, 4.64, None, 6.2, 9.1615, 2.36645),
    3: (6.96, 5.95, None, 1.0, 15.1319, 1.5956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.77306e-04, -2.20401e-05, 2.30383e-07, -7.24634e-10),
    2: (0.0, 4.75343e-04, 1.75058e-05, -1.879e-06, 7.56548e-09),
    7: (0.0, -4.59561e-05, -7.77004e-06, 6.78126e-07, -2.04242e-08),
    16: (0.0, 1.13943e-04, -2.61009e-06, 0.0, 0.0),
    17: (0.0, -2.04178e-04, 2.60289e-06, -2.86408e-07, 5.83704e-09),
}  # fmt: skip


def rows(d7, d16, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.0668, 0.8342, (1.8513, 40.1)),  # 1
        (5.636, 3.6085, None),
        (0.0, 8.5, (1.9037, 31.31)),
        (0.0, 0.9, None),
        (-13.5544, 0.6, (1.883, 40.8)),  # 5
        (489.4156, 2.1878, (1.8211, 24.05)),
        (-12.665, d7, None),
        (0.0, 0.2, None),  # 8: stop
        (16.9159, 2.3, (1.9037, 31.31)),
        (-98.9564, 0.3693, None),  # 10
        (5.841, 3.0, (1.497, 81.6)),
        (-11.2426, 1.0, (1.9037, 31.31)),
        (6.6555, 0.5006, None),
        (97.1653, 0.8778, (1.6259, 35.74)),
        (6.5121, 2.2423, (1.592, 67.02)),  # 15
        (-8.1041, d16, None),
        (18.2455, 2.0607, (1.7725, 49.62)),
        (-15.154, 0.7174, (1.8467, 23.78)),
        (-21.2452, d19, None),
        (0.0, 0.2, (1.5168, 64.19)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5168, 64.19)),
        (0.0, 0.4, None),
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
