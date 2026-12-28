"""US7885013B2/example-8: zoom lens, 8 elements, 4.94 to 47.06 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d16, d20
    1: (4.94, 3.5, 41.14, 0.36, 10.46, 2.98, 7.04, -0.006506),
    2: (8.39, 4.47, 24.965, 2.69, 7.06, 8.03, 6.58, -0.013453),
    3: (14.4, 5.15, 14.625, 8.2, 5.31, 11.42, 6.21, -0.01742),
    4: (26.69, 4.73, 8.02, 13.65, 3.56, 14.25, 5.39, -0.012026),
    5: (47.06, 6.0, 4.68, 15.58, 1.37, 20.9, 4.58, 0.011474),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.76629e-06, -1.37971e-08, 0.0, 0.0),
    4: (0.0, 1.11297e-03, -5.43425e-05, 1.17052e-06, -1.0162e-08),
    5: (0.0, 1.54233e-03, 5.60992e-05, -3.36931e-06, -1.08279e-08),
    8: (0.0, -7.6793e-04, -1.87891e-05, -1.16081e-07, -8.50836e-10),
    10: (0.0, -1.24286e-03, -7.89741e-05, -3.23347e-06, -7.17385e-08),
    11: (0.0, -3.26412e-04, -1.72582e-05, 1.59265e-06, -3.09326e-08),
    13: (0.0, 1.41264e-03, 9.83944e-05, 0.0, 0.0),
    15: (0.0, 3e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.904, 0.8, (1.92286, 18.9)),  # 1
        (15.598, 3.5, (1.7432, 49.34)),
        (-364.392, d3, None),
        (-65.692, 0.8, (1.83481, 42.71)),
        (4.791, 2.33, None),  # 5
        (29.098, 1.54, (1.94595, 17.98)),
        (-17.375, 0.6, (1.83481, 42.71)),
        (23.863, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (4.239, 2.7, (1.497, 81.54)),  # 10
        (-11.441, 0.1, None),
        (6.648, 0.7, (2.0017, 20.64)),
        (4.236, d13, None),
        (-33.457, 1.5, (1.7432, 49.34)),
        (-12.642, 0.0, None),  # 15
        (0.0, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
