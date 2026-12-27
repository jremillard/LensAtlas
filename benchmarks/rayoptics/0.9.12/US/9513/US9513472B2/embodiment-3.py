"""US9513472B2/embodiment-3: zoom lens, 17 elements, 4.64 to 103.103 mm, f/2.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27, d31
    1: (4.6399, 2.90019, 40.822, 0.5, 32.6582, 3.9654, 1.9994, 1.7016, 0.869742),
    2: (21.8705, 2.90032, None, 24.305, 4.7118, 17.0043, 1.9964, 1.5765, 0.859332),
    3: (103.1027, 2.90022, None, 51.2109, 0.5, 4.7742, 21.8535, 1.0264, 0.847249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 4.18016e-05, 6.27207e-07, -6.73152e-09, 1.63026e-11, 8.30852e-15, 0.0),
    8: (0.0, 5.07841e-05, 6.06733e-07, 2.61719e-08, -9.05126e-11, -4.52816e-13, 0.0),
    16: (0.0, 8.17589e-06, -1.31105e-06, 1.31005e-07, -3.43152e-09, 4.2087e-11, -1.53813e-16),
    17: (0.0, 3.82028e-05, -2.62741e-06, 2.19488e-07, -6.05e-09, 7.24108e-11, -5.87135e-16),
    22: (0.0, -1.0123e-04, -6.53434e-07, 5.69916e-08, -1.2103e-09, 0.0, 0.0),
    23: (0.0, 5.6336e-05, -4.20103e-07, 4.76244e-08, -1.09765e-09, 0.0, 0.0),
    26: (0.0, -1.4385e-04, 4.2882e-06, -1.33364e-07, 3.14965e-09, 0.0, 0.0),
    27: (0.0, 4.7811e-04, 6.53552e-06, -3.36027e-07, 7.66131e-09, 0.0, 0.0),
    28: (0.0, 1.83072e-03, -2.71355e-05, 2.63493e-07, 5.50617e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.3196, 1.4, (1.84666, 23.8)),  # 1
        (55.6018, 0.01, (1.56732, 42.8)),
        (55.6018, 5.47, (1.497, 81.6)),
        (-279.4721, 0.15, None),
        (45.2333, 3.43, (1.59282, 68.6)),  # 5
        (109.7211, d6, None),
        (155.7637, 0.7, (1.805, 41)),
        (12.04, 5.3031, None),
        (-25.6356, 0.65, (1.7725, 49.6)),
        (12.0715, 0.01, (1.56732, 42.8)),  # 10
        (12.0715, 3.66, (1.92286, 20.9)),
        (-60.4072, 1.5257, None),
        (-16.3879, 0.55, (1.84666, 23.8)),
        (-33.2512, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (14.078, 2.66, (1.58332, 59.1)),
        (110.6045, 3.2615, None),
        (14.3867, 4.2, (1.48749, 70.4)),
        (-12.4004, 0.01, (1.56732, 42.8)),
        (-12.4004, 0.8, (1.64769, 33.8)),  # 20
        (14.7644, 2.9, None),
        (13.3766, 3.48, (1.51776, 69.9)),
        (-25.0, d23, None),
        (39.0318, 0.5, (1.497, 81.6)),
        (13.1154, d25, None),  # 25
        (12.2784, 3.3, (1.5441, 56.1)),
        (-12.3323, d27, None),
        (-9.8125, 1.09, (1.5441, 56.1)),
        (21.3613, 1.0, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
