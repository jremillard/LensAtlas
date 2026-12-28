"""US10042144B2/embodiment-4: zoom lens, 9 elements, 9.27 to 17.7 mm, f/4.11 to 5.76. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (9.27, 4.11, 55.72, 13.04, 2.25, 5.66, 7.57),
    2: (13.52, 4.94, 45.16, 4.94, 2.55, 4.98, 12.01),
    3: (17.7, 5.76, 37.53, 0.8, 2.85, 4.12, 16.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.388288, 4.21397e-06, 1.8588e-07, -1.3995e-09, 1.16682e-11),
    7: (0.0, -9.92045e-05, 8.97045e-07, -1.17947e-07, 2.90064e-09),
    14: (0.0, 4.67652e-05, 1.12889e-07, 0.0, 0.0),
    17: (-1.40851, -1.99054e-04, -8.02251e-07, 3.30134e-09, -2.72115e-10),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.993, 1.5, (1.58313, 59.4)),  # 1
        (10.13, 8.52, None),
        (75.017, 1.5, (1.6968, 55.5)),
        (11.612, 3.53, None),
        (14.259, 2.1, (2.00069, 25.5)),  # 5
        (21.828, d6, None),
        (14.812, 1.8, (1.85135, 40.1)),
        (-74.045, 0.8, (1.80809, 22.8)),
        (18.318, 1.19, None),
        (30.969, 1.8, (1.55332, 71.7)),  # 10
        (-23.879, 1.05, None),
        (0.0, d12, None),  # 12: stop
        (-17.411, 0.75, (1.55332, 71.7)),
        (-11.449, d14, None),
        (58.46, 2.75, (1.497, 81.5)),  # 15
        (-12.409, 0.92, None),
        (-12.93, 1.05, (1.85135, 40.1)),
        (-112.172, d18, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.1)),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
