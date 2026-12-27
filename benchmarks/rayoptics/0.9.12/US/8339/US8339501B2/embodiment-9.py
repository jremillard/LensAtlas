"""US8339501B2/embodiment-9: zoom lens, 17 elements, 4.601 to 124.316 mm, f/2.9 to 6.1. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d15, d24, d28, d30
    1: (4.6013, 2.90078, 42.2179, 0.236, 31.789, 3.0, 10.3343, 6.9861, 0.89072),
    2: (23.9175, 4.03218, None, 24.9248, 6.054, 2.0, 21.4906, 16.8667, 0.875524),
    3: (124.3159, 6.10179, None, 45.836, 2.1719, 0.0, 43.6032, 6.895, 0.835668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.26112e-04, -2.71189e-06, 4.34753e-08, -5.03943e-10, 2.35625e-12),
    8: (0.0, 8.02387e-05, -4.12155e-06, 7.28579e-08, 1.69321e-09, -1.30855e-10),
    17: (0.0, -7.6777e-05, 1.2817e-07, -5.3804e-09, 0.0, 0.0),
    25: (0.0, 4.78494e-06, -9.75613e-08, 2.23885e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d15, d24, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.0787, 1.25, (1.85026, 32.3)),  # 1
        (41.0059, 0.01, (1.56732, 42.8)),
        (41.0059, 5.428, (1.497, 81.6)),
        (-328.6218, 0.15, None),
        (37.6739, 3.3838, (1.618, 63.3)),  # 5
        (148.1425, d6, None),
        (144.2095, 1.2, (1.8047, 41)),
        (6.9827, 4.7152, None),
        (-20.4063, 0.7, (1.8042, 46.5)),
        (22.392, 0.01, (1.56732, 42.8)),  # 10
        (22.392, 1.488, (1.92286, 20.9)),
        (284.0475, 0.15, None),
        (19.834, 1.2697, (1.92286, 20.9)),
        (50.265, d14, None),
        (0.0, d15, None),  # 15: stop
        (0.0, 1.2, None),
        (13.165, 1.7847, (1.58332, 59.1)),
        (-95.974, 4.175, None),
        (25.7823, 1.256, (1.62299, 58.1)),
        (-41.3991, 0.01, (1.56732, 42.8)),  # 20
        (-41.3991, 0.7, (1.8061, 33.3)),
        (12.9877, 0.5003, None),
        (32.2567, 1.5568, (1.497, 81.6)),
        (-19.0205, d24, None),
        (20.5781, 2.1734, (1.60602, 57.4)),  # 25
        (-27.608, 0.01, (1.56732, 42.8)),
        (-27.608, 0.6, (1.71736, 29.5)),
        (-537.5179, d28, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
