"""US9274326B2/embodiment-5: zoom lens, 7 elements, 3.34 to 15.561 mm, f/3.02 to 7.17. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (3.3398, 3.01623, 70.1983, 11.8558, 3.7, 2.6, 0.519749),
    2: (7.2019, 4.26483, 30.4911, 3.8851, 7.2529, 3.3978, 0.528069),
    3: (15.5612, 7.17231, 14.314, 0.5, 17.516, 2.6, 0.502954),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -6.56376e-04, 1.17944e-04, -4.41215e-06, 4.97553e-08, 0.0, 0.0, 0.0),
    4: (0.0, -1.68637e-03, 3.01662e-04, -1.17333e-05, 1.54893e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.62689e-03, 1.96202e-04, -1.42366e-05, 5.41392e-07, -2.55425e-08, 1.15348e-09, -1.9044e-11),
    6: (0.0, -1.14278e-03, 1.38776e-04, -1.35566e-05, 4.65604e-07, -4.13472e-09, 0.0, 0.0),
    11: (0.0, -8.66551e-03, -9.32939e-04, 8.25287e-06, -5.43877e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -7.81908e-03, -1.34816e-03, 4.93491e-05, -5.102e-06, 0.0, 0.0, 0.0),
    13: (0.0, 1.93926e-03, -3.03323e-04, 1.72439e-05, -2.97228e-07, 0.0, 0.0, 0.0),
    14: (0.0, 2.76253e-03, -3.67896e-04, 1.81351e-05, -2.60658e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.3356, 0.3, (1.72916, 54.7)),  # 1
        (6.672, 3.4365, None),
        (2000.0, 0.3, (1.8047, 41)),
        (9.1169, 0.91, None),
        (7.7702, 1.3374, (2.102, 16.8)),  # 5
        (11.5464, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (4.0923, 2.4532, (1.59282, 68.6)),
        (-8.679, 0.4, (2.00272, 19.3)),
        (-14.1812, 0.15, None),  # 10
        (3.9441, 0.6, (1.6069, 27)),
        (2.7513, d12, None),
        (-319.3402, 1.1009, (1.52996, 55.8)),
        (-14.4735, d14, None),
        (0.0, 0.6, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
