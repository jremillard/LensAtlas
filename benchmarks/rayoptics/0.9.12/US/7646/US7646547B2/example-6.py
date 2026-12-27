"""US7646547B2/example-6: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.02 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d10, d12
    1: (6.8, 3.02, 32.51, 10.74, 3.12, 2.54),
    2: (13.73, 4.68, None, 3.88, 10.34, 1.76),
    3: (19.6, 6.0, None, 1.59, 15.3, 1.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.54348e-04, -8.86833e-06, 2.2167e-07, -2.53096e-09),
    3: (0.0, 1.83539e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.39402e-04, 6.2947e-05, -1.20011e-05, 9.09887e-07),
    7: (0.0, 5.75303e-04, 6.03497e-05, -1.13984e-05, 9.36213e-07),
    12: (0.0, 5.72875e-04, -2.78681e-05, 8.4903e-07, -1.01158e-08),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.953, 0.5, (1.497, 81.54)),  # 1
        (15.249, 1.15, (1.84666, 23.78)),
        (26.475, d3, None),
        (0.0, -0.04, None),  # 4: stop
        (8.978, 1.6, (1.72916, 54.68)),  # 5
        (-20.0, 1.2, (1.497, 81.54)),
        (74.759, 0.1, None),
        (7.513, 1.75, (1.83481, 42.71)),
        (-9.872, 1.74, (1.76182, 26.52)),
        (4.335, d10, None),  # 10
        (25.0, 1.9, (1.8061, 40.92)),
        (-12.236, d12, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.42, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
