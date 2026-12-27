"""US8023199B2/example-11: zoom lens, 6 elements, 4.53 to 21.74 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12
    1: (4.53, 3.5, 33.355, 20.89, 9.17),
    2: (9.8, 4.73, None, 7.71, 14.58),
    3: (21.74, 6.0, None, 1.5, 26.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.96735e-04, -5.86402e-06, 2.68139e-08, 0.0),
    2: (-3.135, 1.06684e-03, 3.90797e-07, 1.06988e-07, 5.40454e-09),
    3: (0.0, -4.60151e-04, 0.0, 0.0, 0.0),
    4: (0.0, -3.68226e-04, -5.80043e-06, -1.2768e-07, 0.0),
    6: (-0.454, -1.98428e-05, 3.40216e-05, -5.53012e-06, 7.546e-07),
    7: (0.0, 5.25522e-04, 3.55408e-05, -4.55674e-06, 9.08474e-07),
    8: (0.0, -6.1507e-05, 7.18222e-06, -8.3523e-07, 0.0),
    10: (0.0, 4.45145e-04, 1.61644e-05, 5.46733e-06, 0.0),
    11: (0.0, 1.64232e-04, 9.08926e-05, 5.96204e-06, 0.0),
    12: (0.0, -7.61266e-04, 3.7679e-05, -5.95767e-06, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-20.941, 0.7, (1.85135, 40.1)),  # 1
        (6.7, 1.52, None),
        (13.067, 2.0, (2.0017, 20.6)),
        (55.782, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.409, 2.0, (1.6516, 58.55)),
        (-26.684, 0.1, None),
        (46.622, 1.75, (1.902, 25.1)),
        (-25.074, 0.6, (1.90366, 31.32)),
        (4.726, 0.6, None),  # 10
        (9.779, 1.8, (1.497, 81.54)),
        (-9.725, d12, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.4, (1.517, 64.2)),  # 15
        (0.0, 0.36, None),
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
