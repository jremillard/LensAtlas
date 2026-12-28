"""US10156707B2/example-9: zoom lens, 8 elements, 4.53 to 34.2 mm, f/3.53 to 6.12. RayOptics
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
STOP = 10  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (4.53, 3.53, 42.885, 0.4, 10.202, 4.0, 3.707),
    2: (12.5, 5.45, 18.285, 3.999, 3.627, 10.166, 4.782),
    3: (34.2, 6.12, 6.74, 12.537, 0.394, 12.84, 4.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.47e-05, -1.66e-08, 0.0),
    6: (0.0, -6.77e-04, -9.76e-05, 7.3e-06),
    7: (0.0, -1.29e-03, -6e-05, 5.57e-06),
    11: (0.0, -6.26e-04, 0.0, 0.0),
    12: (0.0, 2.82e-03, 1.41e-05, 0.0),
    14: (0.0, 2.77e-03, 3.27e-04, 9.07e-05),
    15: (0.0, 4.31e-05, 1.21e-05, -2.15e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.2088, 0.4, (1.8467, 23.8)),  # 1
        (11.0756, 2.4, (1.6226, 58.19)),
        (-240.5554, d3, None),
        (-88.0063, 0.3, (1.8348, 42.73)),
        (4.5877, 2.0, None),  # 5
        (-100.0, 0.6, (1.5311, 55.9)),
        (9.6801, 0.1, None),
        (8.6174, 1.0, (1.946, 17.98)),
        (21.2278, d9, None),
        (0.0, 0.2, None),  # 10: stop
        (3.7223, 2.4, (1.5891, 61.24)),
        (-9.3242, 0.4, None),
        (-90.0, 0.6, (1.6355, 23.89)),
        (5.0319, d14, None),
        (20.0, 1.4, (1.5311, 55.9)),  # 15
        (-45.0, d16, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, 0.5, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
