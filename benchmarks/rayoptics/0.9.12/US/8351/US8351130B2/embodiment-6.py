"""US8351130B2/embodiment-6: zoom lens, 9 elements, 4.95 to 28.61 mm, f/2.87 to 4.6. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d11, d18, d20
    1: (4.95, 2.87, 34.56, 0.7, 33.51, 12.02, 4.22, 12.33),
    2: (13.48, 4.51, 16.04, 8.84, 17.15, 1.69, 8.49, 19.14),
    3: (100.0, 5.73, 2.22, 41.68, 2.17, 2.69, 27.83, 16.43),
    4: (6.42, 3.32, 31.1, 1.52, 28.64, 7.3, 6.14, 13.18),
    5: (28.61, 4.6, 7.71, 23.19, 6.4, 5.19, 11.75, 24.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.301923, -1.71502e-06, 4.11023e-09, 1.59127e-11),
    4: (-10.2007, 8.4245e-09, 9.20998e-09, 3.98408e-13),
    12: (-1.34167, 9.53786e-05, -2.44674e-08, 4.22721e-09),
    13: (1036.31, 3.34184e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d11, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.574, 1.1, (1.8061, 33.3)),  # 1
        (40.349, 0.2, None),
        (26.709, 5.5, (1.497, 81.5)),
        (-84.904, d4, None),
        (108.417, 1.0, (1.883, 40.8)),  # 5
        (8.202, 4.0, None),
        (-36.778, 0.7, (1.883, 40.8)),
        (39.577, 0.2, None),
        (16.659, 2.0, (1.94595, 18)),
        (88.16, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (9.278, 3.0, (1.58313, 59.4)),
        (-287.912, 1.7, None),
        (20.285, 0.7, (1.84666, 23.9)),
        (9.101, 1.0, None),  # 15
        (-1903.336, 2.0, (1.48749, 70.2)),
        (-19.642, 0.3, None),
        (0.0, d18, None),
        (20.56, 2.0, (1.48749, 70.2)),
        (154.16, d20, None),  # 20
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
