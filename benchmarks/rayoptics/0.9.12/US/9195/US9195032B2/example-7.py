"""US9195032B2/example-7: zoom lens, 8 elements, 4.93 to 19.26 mm, f/2.04 to 4.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.93, 2.04, 40.655, 17.91, 3.51, 2.1, 2.06),
    2: (9.58, 3.28, None, 10.36, 1.12, 13.25, 0.82),
    3: (19.26, 4.88, None, 1.1, 3.07, 20.89, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.21889e-04, 9.77481e-06, -2.27194e-07, 2.41713e-09),
    2: (0.0, -9.39369e-04, 4.83003e-06, -3.13895e-07, 0.0),
    6: (0.0, 1.51335e-05, 3.40697e-07, 0.0, 0.0),
    8: (0.0, -2.25534e-04, -2.31764e-06, -2.31822e-08, 0.0),
    9: (0.0, 2.79817e-04, -2.89422e-06, 8.12041e-08, 0.0),
    18: (0.0, 9.93323e-04, -2.81941e-05, 2.53008e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-43.195, 0.71, (1.7432, 49.34)),  # 1
        (6.532, 2.26, None),
        (0.0, 9.4, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (19.618, 1.58, (1.92286, 20.88)),  # 5
        (40.454, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (7.1, 3.7, (1.497, 81.61)),
        (-19.738, 0.2, None),
        (11.344, 2.42, (1.51633, 64.14)),  # 10
        (-26.489, 0.7, (1.883, 40.76)),
        (5.901, 0.58, None),
        (7.786, 2.02, (1.497, 81.61)),
        (-15.169, d14, None),
        (25.467, 1.3, (1.51633, 64.14)),  # 15
        (7.121, d16, None),
        (-328.706, 1.53, (1.7432, 49.34)),
        (-12.674, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
