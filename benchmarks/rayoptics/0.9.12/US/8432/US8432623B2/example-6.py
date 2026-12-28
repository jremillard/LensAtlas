"""US8432623B2/example-6: zoom lens, 10 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d15
    1: (4.8, 3.4, 43.655, 15.48, 2.07, 2.41),
    2: (10.5, 5.37, None, 5.08, 7.4, 2.47),
    3: (23.06, 6.0, None, 0.15, 19.22, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.3026e-04, -3.47614e-06, 6.43003e-09, 0.0),
    2: (-1.019, 3.44903e-04, 7.53971e-06, -2.31782e-07, 0.0),
    6: (0.0, -1.77953e-04, 3.19308e-05, -9.46289e-07, 0.0),
    8: (0.0, 8.31722e-04, 2.66723e-04, 8.90542e-08, 0.0),
    11: (0.0, 1.69449e-03, -1.72052e-04, 3.28635e-05, 0.0),
    15: (0.0, 1.5e-04, -3e-06, 0.0, 0.0),
    16: (0.0, -5.71029e-04, -5.10945e-05, 1.85733e-06, 0.0),
    17: (0.0, 1.85833e-04, -1.66266e-04, 1.12858e-05, -2.90326e-07),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-27.217, 0.85, (1.85135, 40.1)),  # 1
        (6.523, 1.3, None),
        (10.56, 1.8, (2.0018, 19.3)),
        (30.216, d4, None),
        (0.0, 0.0, None),  # 5
        (5.203, 1.5, (1.85135, 40.1)),
        (17.507, 0.8, (1.902, 25.1)),
        (4.446, 0.3, (1.51556, 37.55)),
        (4.73, 1.37, (2.00069, 25.46)),
        (4.1, 1.78, (1.497, 81.54)),  # 10
        (-23.372, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-285.731, 0.6, (1.883, 40.76)),
        (10.71, 2.3, (1.73077, 40.5)),
        (-10.51, d15, None),  # 15
        (-9.8, 0.85, (1.5254, 56)),
        (-546.836, 0.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.37, None),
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
