"""US7589908B2/example-2: zoom lens, 11 elements, 5 to 68.7 mm, f/1.85 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.0, 1.85, 28.2, 0.75, 19.33, 7.71, 5.44),
    2: (23.59, 2.7, 6.48, 14.53, 5.55, 2.86, 10.3),
    3: (68.7, 3.0, 2.23, 19.37, 0.7, 10.36, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.329687, -3.30543e-05, -5.72043e-07, 6.00834e-09),
    17: (-2.09746, -4.52812e-05, -4.39745e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.365, 1.2, (1.84666, 23.9)),  # 1
        (21.206, 4.9, (1.60311, 60.6)),
        (-905.732, 0.2, None),
        (19.948, 3.25, (1.60311, 60.6)),
        (56.239, d5, None),  # 5
        (59.921, 0.7, (1.883, 40.8)),
        (5.627, 2.3, None),
        (-18.93, 0.6, (1.7725, 49.6)),
        (13.123, 0.73, None),
        (11.845, 1.4, (1.92286, 18.9)),  # 10
        (88.886, d11, None),
        (9.223, 2.6, (1.58313, 59.4)),
        (614.034, 1.3, None),
        (0.0, 2.2, None),  # 14: stop
        (127.18, 0.6, (1.76182, 26.5)),  # 15
        (10.13, 0.32, None),
        (11.718, 2.1, (1.58313, 59.4)),
        (-30.178, d18, None),
        (14.871, 2.3, (1.6968, 55.5)),
        (-18.738, 0.6, (1.84666, 23.9)),  # 20
        (-72.687, d21, None),
        (0.0, 2.1, (1.51633, 64.1)),
        (0.0, 1.45, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
