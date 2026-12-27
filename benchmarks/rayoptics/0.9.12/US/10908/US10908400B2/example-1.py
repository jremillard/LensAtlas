"""US10908400B2/example-1: zoom lens, 9 elements, 2.25 to 12.04 mm, f/1.44 to 2.58. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.25, 1.44, 40.5, 1.06, 11.09, 4.94, 1.77),
    2: (7.12, 2.01, None, 9.18, 2.97, 2.97, 3.74),
    3: (12.04, 2.58, None, 10.74, 1.4, 1.0, 5.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.29709e-03, 1.32144e-05, -1.02709e-05, 6.43379e-07, -4.25073e-08),
    12: (0.0, 4.56386e-04, 5.69296e-06, -5.33974e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.341, 3.81, (1.7725, 49.6)),  # 1
        (-81.033, 0.6, (1.95906, 17.5)),
        (494.995, d3, None),
        (-144.031, 0.4, (2.001, 29.1)),
        (4.864, 2.2, None),  # 5
        (-14.518, 0.35, (1.7725, 49.6)),
        (16.027, 0.48, None),
        (12.802, 1.35, (1.95906, 17.5)),
        (-59.102, d9, None),
        (0.0, d10, None),  # 10: stop
        (4.58, 2.13, (1.58313, 59.4)),
        (-16.321, 0.15, None),
        (5.039, 1.72, (1.497, 81.5)),
        (27.781, 0.4, (2.00069, 25.5)),
        (3.26, 0.47, None),  # 15
        (6.829, 1.19, (1.6968, 55.5)),
        (-17.276, d17, None),
        (0.0, 1.1, (1.51, 60)),
        (0.0, 1.79, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
