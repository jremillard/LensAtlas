"""US12411324B2/example-4: zoom lens, 16 elements, 10.5 to 19.69 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d11, d17, d27
    1: (10.5, 4.12, 61.7, 19.92, 1.3, 3.29, 8.15),
    2: (14.59, 4.12, 55.21, 9.22, 1.74, 2.85, 15.99),
    3: (19.69, 4.12, 47.7, 2.25, 1.92, 2.67, 25.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.73444e-06, -2.04458e-10, -1.1071e-12, 8.13351e-16, 0.0),
    2: (-1.08469, 5.05865e-06, -4.69295e-09, 1.90605e-13, -1.15249e-13, 1.09903e-16),
    5: (1.07137, 5.9554e-05, -1.59697e-07, 1.46894e-10, 0.0, 0.0),
    6: (3.15076, 6.00822e-05, -1.25125e-07, -9.05637e-10, 3.54713e-12, 0.0),
    27: (0.0, 3.81421e-05, 6.96414e-08, -6.50446e-10, 8.82367e-14, 0.0),
}  # fmt: skip


def rows(d10, d11, d17, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.725, 3.5, (1.58313, 59.4)),  # 1
        (16.247, 8.0, None),
        (47.182, 2.3, (1.8515, 40.8)),
        (16.606, 13.49, None),
        (-27.537, 2.3, (1.43875, 94.7)),  # 5
        (48.093, 1.58, None),
        (31.644, 5.3, (1.738, 32.3)),
        (-46.0, 0.4, None),
        (-38.0, 1.2, (1.804, 46.5)),
        (-176.688, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (20.075, 1.0, (1.92286, 18.9)),
        (11.75, 4.8, (1.66672, 48.3)),
        (-366.339, 0.52, None),
        (-54.856, 1.0, (1.8707, 40.7)),  # 15
        (12.212, 4.92, (1.84666, 23.9)),
        (-93.053, d17, None),
        (16.685, 1.2, (1.91082, 35.3)),
        (12.147, 7.91, (1.497, 81.5)),
        (-19.012, 0.2, None),  # 20
        (-28.442, 1.1, (1.90043, 37.4)),
        (174.067, 0.2, None),
        (18.819, 1.5, (1.95375, 32.3)),
        (11.822, 9.62, (1.497, 81.5)),
        (-29.854, 1.0, None),  # 25
        (-20.39, 1.5, (1.854, 40.4)),
        (-55.0, d27, None),
        (277.215, 3.5, (1.84666, 23.9)),
        (-157.1, 13.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
