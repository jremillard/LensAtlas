"""US9715092B2/embodiment-1: zoom lens, 10 elements, 1.67 to 8.37 mm, f/1.6 to 3.5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.67, 1.6, None, 25.26, 1.5, 1.78),
    2: (2.77, 1.85, None, 13.07, 3.77, 2.64),
    3: (8.37, 3.5, 27.52, 1.5, 8.49, 14.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.138286, -7.49796e-05, -3.15768e-07, 1.88748e-09, 6.26009e-11),
    11: (0.0, 1.22542e-04, -5.62573e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.064, 1.1, (1.788, 47.4)),  # 1
        (11.648, 4.71, None),
        (38.228, 0.75, (1.788, 47.4)),
        (7.236, 8.61, None),
        (-19.301, 0.45, (1.755, 52.3)),  # 5
        (18.322, 0.15, None),
        (16.294, 1.66, (1.95906, 17.5)),
        (135.475, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (12.509, 6.0, (1.6935, 53.2)),  # 10
        (-43.88, 2.24, None),
        (36.329, 0.4, (1.84666, 23.8)),
        (9.146, 2.92, (1.497, 81.5)),
        (-16.179, 0.15, None),
        (819.957, 1.1, (1.497, 81.5)),  # 15
        (-26.056, d16, None),
        (-40.224, 0.7, (1.7725, 49.6)),
        (184.665, d18, None),
        (15.913, 2.04, (1.497, 81.5)),
        (-36.252, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
