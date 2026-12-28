"""US8873158B2/embodiment-3: zoom lens, 7 elements, 3.71 to 17.88 mm, f/2.84 to 6.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (3.71, 2.84, 48.2, 16.08, 3.22, 3.15),
    2: (9.35, 3.98, 23.29, 4.93, 9.89, 3.1),
    3: (17.88, 6.08, 12.21, 1.43, 19.9, 3.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (28.5563, 1.2074e-04, 1.53578e-06, -3.05476e-08, 1.74873e-11, 2.69089e-12),
    2: (-2.14357, 1.24873e-03, -9.2252e-06, 5.07448e-07, -1.21724e-08, 2.31457e-11),
    5: (-0.100914, -2.66821e-04, -3.80277e-06, -5.18226e-07, 5.11737e-08, 0.0),
    13: (-46.5118, -1.09598e-04, -5.43218e-06, 3.22289e-07, -6.60458e-09, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-46.123, 1.0, (1.85135, 40.1)),  # 1
        (5.587, 1.72, None),
        (9.005, 1.6, (2.14352, 17.8)),
        (15.203, d4, None),
        (5.879, 1.3, (1.883, 40.8)),  # 5
        (47.019, 0.2, None),
        (7.484, 1.3, (1.804, 46.6)),
        (-19.726, 0.4, (2.00069, 25.5)),
        (4.223, 0.54, None),
        (26.114, 1.0, (1.883, 40.8)),  # 10
        (-18.947, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-98.523, 1.6, (1.85135, 40.1)),
        (-14.626, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
