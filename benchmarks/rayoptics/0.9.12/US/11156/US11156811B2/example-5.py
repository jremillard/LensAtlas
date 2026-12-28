"""US11156811B2/example-5: zoom lens, 21 elements, 28 to 220 mm, f/4.12 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d24, d29, d32, d35
    1: (28.0, 4.12, 34.16, 1.09, 23.9, 3.36, 11.36, 7.3, 8.43, 11.2),
    2: (70.0, 5.4, 17.18, 27.25, 12.01, 3.25, 5.48, 5.43, 13.83, 28.85),
    3: (220.0, 6.49, 5.62, 63.65, 2.84, 1.0, 1.0, 1.5, 25.68, 39.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -2.52096e-06, 5.38839e-08, 6.58401e-11, -8.44353e-14, 4.00412e-15),
    26: (0.0, 2.22129e-05, 5.42206e-08, 1.23891e-10, -3.37779e-13, 5.84579e-15),
}  # fmt: skip


def rows(d5, d12, d21, d24, d29, d32, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.913, 2.0, (1.90366, 31.3)),  # 1
        (70.021, 6.89, (1.497, 81.5)),
        (575.047, 0.15, None),
        (70.651, 6.6, (1.497, 81.5)),
        (843.74, d5, None),  # 5
        (8705.783, 1.5, (1.8515, 40.8)),
        (26.703, 4.09, None),
        (-100.451, 1.4, (1.53775, 74.7)),
        (29.309, 3.67, (1.89286, 20.4)),
        (582.228, 1.45, None),  # 10
        (-52.899, 1.2, (1.83481, 42.7)),
        (236.369, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (37.292, 3.13, (1.58144, 40.8)),
        (-91.96, 0.2, None),  # 15
        (29.474, 4.52, (1.60342, 38)),
        (-74.475, 1.0, (1.95375, 32.3)),
        (36.941, 1.17, None),
        (43.325, 1.0, (2.001, 29.1)),
        (22.233, 3.81, (1.717, 47.9)),  # 20
        (-84.57, d21, None),
        (-25.413, 3.04, (1.9165, 31.6)),
        (-14.05, 1.0, (1.801, 35)),
        (-103.258, d24, None),
        (47.545, 4.96, (1.58313, 59.4)),  # 25
        (-40.36, 1.21, None),
        (250.856, 1.5, (1.85478, 24.8)),
        (55.271, 9.97, (1.43875, 94.7)),
        (-25.459, d29, None),
        (280.001, 3.49, (2.00069, 25.5)),  # 30
        (-44.623, 1.35, (1.8919, 37.1)),
        (35.472, d32, None),
        (-27.708, 1.5, (1.9165, 31.6)),
        (200.098, 6.32, (1.89286, 20.4)),
        (-44.441, d35, None),  # 35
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
