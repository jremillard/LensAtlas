"""US11061203B2/example-4: zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d18, d23, d25
    1: (12.35, 1.75, 41.04, 46.75, 1.34, 1.66, 10.69, 1.5),
    2: (24.78, 2.8, 23.46, 24.85, 12.33, 19.52, 2.73, 2.5),
    3: (49.4, 4.3, 12.28, 2.95, 35.03, 18.99, 2.73, 2.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.66569e-05, -1.28563e-08, -5.41482e-10, 3.44305e-12, -1.06396e-14),
    9: (0.0, -6.10487e-06, -1.14451e-08, -4.3786e-10, 2.76154e-12, -8.14534e-15),
}  # fmt: skip


def rows(d6, d15, d18, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.43, 2.0, (1.83481, 42.7)),  # 1
        (20.329, 12.15, None),
        (-56.059, 1.5, (1.48749, 70.2)),
        (99.972, 1.25, None),
        (52.095, 3.18, (1.89286, 20.4)),  # 5
        (158.838, d6, None),
        (0.0, 0.7, None),  # 7: stop
        (47.544, 6.25, (1.58313, 59.4)),
        (-70.35, 4.0, None),
        (26.719, 4.89, (1.497, 81.5)),  # 10
        (-71.207, 1.6, None),
        (130.892, 0.9, (1.90366, 31.3)),
        (21.914, 1.79, None),
        (55.244, 2.91, (1.497, 81.5)),
        (-39.195, d15, None),  # 15
        (-33.133, 0.8, (1.497, 81.5)),
        (47.935, 2.44, (1.68893, 31.1)),
        (116.359, d18, None),
        (32.66, 6.38, (1.83481, 42.7)),
        (-60.13, 1.2, (1.68893, 31.1)),  # 20
        (21.586, 1.09, None),
        (26.117, 5.17, (1.497, 81.5)),
        (-40.854, d23, None),
        (-26.074, 1.0, (1.497, 81.5)),
        (-110.316, d25, None),  # 25
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 4.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
