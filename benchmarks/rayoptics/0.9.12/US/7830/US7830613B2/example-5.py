"""US7830613B2/example-5: zoom lens, 9 elements, 5.06 to 34.09 mm, f/3.14 to 6.04. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (5.06, 3.14, 40.755, 0.25, 11.22, 5.53, 1.96),
    2: (12.86, 4.03, None, 6.34, 3.94, 6.01, 5.69),
    3: (34.09, 6.04, None, 11.7, 0.7, 16.9, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (7.548, -7.20453e-04, 4.6025e-06, 0.0),
    7: (-19.224, -3.45511e-04, -1.38155e-05, 0.0),
    11: (-0.986, 7.82686e-04, -9.1623e-05, 0.0),
    12: (-4.094, 1.33854e-04, -1.75238e-04, 1.11412e-05),
    14: (-0.696, 2.85239e-03, 2.68798e-04, 0.0),
    15: (0.0, 4.2297e-05, -4.51175e-06, 0.0),
    17: (0.0, -5.7322e-04, 2.6052e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.912, 0.8, (1.84666, 23.78)),  # 1
        (12.037, 2.98, (1.7725, 49.6)),
        (85.075, d3, None),
        (52.269, 0.75, (1.883, 40.76)),
        (4.5, 2.41, None),  # 5
        (-30.82, 0.6, (1.58313, 59.38)),
        (14.57, 0.1, None),
        (10.821, 1.24, (1.94595, 17.98)),
        (42.997, d9, None),
        (0.0, -0.3, None),  # 10: stop
        (4.174, 1.89, (1.497, 81.61)),
        (-12.814, 0.1, None),
        (6.462, 1.35, (2.10225, 16.8)),
        (3.994, d14, None),
        (15.0, 1.48, (1.52542, 55.78)),  # 15
        (-60.061, d16, None),
        (-15.0, 0.8, (1.52542, 55.78)),
        (-14.474, 0.1, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
