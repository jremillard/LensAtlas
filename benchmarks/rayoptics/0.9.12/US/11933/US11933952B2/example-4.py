"""US11933952B2/example-4: zoom lens, 22 elements, 20.63 to 49.72 mm, f/2.76 to 2.75. RayOptics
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
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d17, d24, d30
    1: (20.63, 2.76, 49.9, 20.17, 27.04, 1.5, 15.39),
    2: (24.6, 2.76, None, 12.67, 25.6, 12.11, 13.72),
    3: (29.33, 2.76, None, 8.1, 21.78, 22.94, 11.28),
    4: (49.72, 2.75, None, 4.9, 0.96, 56.79, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.1645021e-06, -6.4790574e-10, 1.9634072e-13, -1.1436183e-17),
    3: (0.0, -1.0672842e-06, 2.5570065e-10, 9.0587816e-14, -1.2629887e-16),
    16: (0.0, 4.9202486e-07, 1.2783699e-11, 2.9844331e-13, -1.3930836e-16),
    40: (0.0, 3.5270396e-06, 2.0385787e-09, -4.2307857e-12, 6.4310632e-15),
}  # fmt: skip


def rows(d15, d17, d24, d30):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (184.3774, 2.01, (1.72916, 54.68)),  # 1
        (35.6392, 19.4, None),
        (371.4261, 1.99, (1.738, 32.33)),
        (89.0648, 10.48, None),
        (-93.6294, 2.02, (1.6956, 59.05)),  # 5
        (-281.0081, 4.1, (1.80518, 25.46)),
        (-99.3089, 1.78, None),
        (-78.8307, 2.0, (1.437, 95.1)),
        (-3680.612, 0.96, None),
        (273.5015, 7.44, (1.61266, 44.46)),  # 10
        (-101.3894, 0.12, None),
        (141.5759, 1.5, (1.84666, 23.78)),
        (87.5717, 6.8, None),
        (86.3277, 1.49, (1.72825, 28.46)),
        (58.4581, d15, None),  # 15
        (156.2887, 3.53, (1.883, 40.76)),
        (5784.3092, d17, None),
        (512.4732, 3.94, (1.55232, 63.46)),
        (-103.7383, 1.29, (1.85, 27.03)),
        (-270.9544, 0.12, None),  # 20
        (88.4798, 3.96, (1.497, 81.61)),
        (1123.1481, 10.99, None),
        (84.8613, 6.13, (1.497, 81.61)),
        (-187.7387, d24, None),
        (0.0, 1.5, None),  # 25: stop
        (87.7166, 4.72, (1.84666, 23.78)),
        (-45.4567, 0.99, (1.8485, 43.79)),
        (85.0223, 4.44, None),
        (-39.3271, 1.0, (1.90043, 37.37)),
        (-696.1199, d30, None),  # 30
        (228.8212, 1.0, (1.8485, 43.79)),
        (42.4855, 9.47, (1.59282, 68.62)),
        (-48.9037, 0.38, None),
        (56.7175, 9.99, (1.497, 81.61)),
        (-54.1103, 0.37, None),  # 35
        (58.9077, 3.85, (1.56384, 60.67)),
        (189.3886, 3.11, None),
        (-127.1766, 1.49, (1.8, 29.84)),
        (42.2876, 5.47, (1.437, 95.1)),
        (3581.1101, 48.99, None),  # 40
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
