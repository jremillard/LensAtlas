"""US8432464B2/example-4: zoom lens, 12 elements, 4.52 to 47.51 mm, f/4.19 to 6.84. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d23
    1: (4.52, 4.19, 43.065, 0.5, 12.01, 4.36, 9.56, 3.13),
    2: (20.66, 5.8, None, 8.37, 4.14, 0.35, 9.04, 7.67),
    3: (47.51, 6.84, None, 11.51, 1.0, 1.8, 1.98, 13.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-4.467, 4.03959e-04, -1.70441e-06, 1.72129e-08),
    5: (-3.0, -8.21321e-05, 9.69689e-07, -1.25272e-08),
    6: (1.464, 3.35955e-05, 9.19573e-07, -4.97736e-09),
    9: (0.0, 2.86004e-04, 0.0, 0.0),
    10: (0.0, -7.24011e-04, 3.64235e-06, 0.0),
    15: (0.0, -3.3459e-04, -4.78611e-06, 0.0),
    20: (0.0, -4.11171e-04, 0.0, 0.0),
    21: (0.0, 2.42732e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.518, 0.6, (1.84666, 23.78)),  # 1
        (11.428, 2.7, None),
        (0.0, 11.97, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (19.605, 3.0, (1.497, 81.54)),  # 5
        (-15.158, 0.2, None),
        (38.855, 2.3, (1.72916, 54.68)),
        (-38.503, d8, None),
        (-13.098, 0.4, (1.80139, 45.45)),
        (6.964, 1.48, None),  # 10
        (-14.105, 0.5, (2.0182, 28.03)),
        (9.045, 1.72, (1.94362, 17.55)),
        (-14.75, d13, None),
        (0.0, 0.9, None),  # 14: stop
        (6.851, 1.45, (1.497, 81.54)),  # 15
        (15.699, d16, None),
        (125.536, 3.83, (1.497, 81.54)),
        (-9.42, 0.5, (1.99165, 26.93)),
        (-40.393, 0.2, None),
        (21.383, 2.6, (1.5318, 56)),  # 20
        (-7.973, d21, None),
        (14.105, 1.1, (1.90259, 32.5)),
        (5.168, d23, None),
        (11.884, 2.83, (1.497, 81.6)),
        (-11.931, 0.15, None),  # 25
        (0.0, 0.42, (1.5488, 67)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl / 1.51633
    # From surface 25, with the plates and the glass before the image as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl / 1.51633 + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
