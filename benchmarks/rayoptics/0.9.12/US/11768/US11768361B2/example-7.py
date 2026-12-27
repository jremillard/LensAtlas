"""US11768361B2/example-7: zoom lens, 21 elements, 30.42 to 180 mm, f/4 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d29, d32, d35
    1: (30.42, 4.0, 24.3, 0.75, 33.63, 8.33, 7.36, 12.22),
    2: (63.05, 5.6, None, 18.81, 16.84, 5.8, 15.55, 27.1),
    3: (180.0, 6.3, None, 55.75, 2.35, 1.5, 36.19, 39.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -5.95452e-07, 5.55283e-08, 1.28438e-10, -2.78022e-14, 2.32006e-15),
    26: (0.0, 1.68186e-05, 6.56287e-08, 1.50018e-10, 4.70835e-13, 1.81236e-15),
}  # fmt: skip


def rows(d5, d12, d29, d32, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.114, 2.0, (1.71736, 29.5)),  # 1
        (53.75, 9.22, (1.497, 81.5)),
        (265.884, 0.15, None),
        (123.623, 4.38, (1.497, 81.5)),
        (521.726, d5, None),  # 5
        (140.486, 1.5, (2.001, 29.1)),
        (29.327, 7.61, None),
        (-137.779, 1.4, (1.53775, 74.7)),
        (32.226, 6.11, (1.89286, 20.4)),
        (-370.208, 6.29, None),  # 10
        (-43.812, 1.2, (1.834, 37.2)),
        (2951.301, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (28.167, 3.54, (1.65412, 39.7)),
        (-336.514, 1.08, None),  # 15
        (38.028, 6.16, (1.64769, 33.8)),
        (-50.895, 1.0, (1.95375, 32.3)),
        (31.311, 1.21, None),
        (36.919, 1.22, (1.95375, 32.3)),
        (19.637, 3.96, (1.6935, 50.8)),  # 20
        (-96.605, 1.89, None),
        (-30.254, 3.4, (1.8919, 37.1)),
        (-13.907, 1.5, (1.801, 35)),
        (375.894, 9.32, None),
        (65.535, 4.06, (1.58313, 59.4)),  # 25
        (-45.696, 11.95, None),
        (134.05, 1.5, (1.9165, 31.6)),
        (55.583, 9.68, (1.497, 81.5)),
        (-26.816, d29, None),
        (-772.801, 3.88, (2.00069, 25.5)),  # 30
        (-38.671, 1.35, (1.8919, 37.1)),
        (60.44, d32, None),
        (-34.241, 1.5, (1.8919, 37.1)),
        (608.875, 4.28, (1.92286, 18.9)),
        (-90.034, d35, None),  # 35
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
