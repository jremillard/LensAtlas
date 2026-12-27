"""US8437090B2/example-5: zoom lens, 12 elements, 5.01 to 68.25 mm, f/3.08 to 6.08. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.01, 3.08, 38.19, 0.69, 14.63, 1.9, 1.6, 6.7),
    2: (16.66, 4.34, None, 11.39, 3.75, 2.45, 3.07, 13.85),
    3: (68.25, 6.08, None, 26.74, 0.69, 3.59, 21.07, 7.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.08028, 7.05087e-04, 2.09739e-05, -7.34249e-07, 2.84558e-08),
    12: (-1.42301, 8.27856e-05, 1.64853e-05, 2.43605e-06, -2.21873e-07),
    13: (-165.69, 1.77865e-05, 2.70905e-05, 1.92902e-06, -2.07273e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.956, 0.9, (1.84666, 23.9)),  # 1
        (28.657, 2.4, (1.497, 81.5)),
        (383.163, 0.2, None),
        (28.893, 1.95, (1.6968, 55.5)),
        (126.728, d5, None),  # 5
        (-112.475, 0.95, (1.85135, 40.1)),
        (5.364, 2.13, None),
        (-34.451, 0.6, (1.804, 46.6)),
        (19.993, 0.2, None),
        (10.523, 1.3, (1.92286, 18.9)),  # 10
        (59.521, d11, None),
        (7.637, 1.4, (1.58313, 59.4)),
        (-48.324, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (13.71, 0.6, (1.94595, 18)),  # 15
        (7.544, 0.48, None),
        (60.712, 1.45, (1.60311, 60.6)),
        (-9.339, d18, None),
        (-15.865, 0.5, (1.48749, 70.2)),
        (45.081, d20, None),  # 20
        (17.556, 2.2, (1.6968, 55.5)),
        (-32.092, 0.6, (1.92286, 18.9)),
        (-67.453, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.4, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
