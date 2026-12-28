"""US11150451B2/example-1: zoom lens, 13 elements, 51.5 to 242.5 mm, f/4.49 to 6.35. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d24
    1: (51.5, 4.49, 16.0, 2.5, 28.894, 21.267, 19.64181),
    2: (146.99, 5.35, 5.5, 30.824, 10.857, 10.703, 42.682647),
    3: (242.5, 6.35, 3.4, 37.428, 1.75, 2.182, 69.910782),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -8.52477e-06, -4.03131e-09, 1.30869e-11, -1.23416e-13),
}  # fmt: skip


def rows(d5, d12, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.6594, 3.856, (1.5168, 63.9)),  # 1
        (154.73019, 0.15, None),
        (60.57662, 2.0, (1.8919, 37.1)),
        (35.51015, 7.425, (1.49782, 82.6)),
        (-265.34719, d5, None),  # 5
        (101.41493, 1.5, (1.49782, 82.6)),
        (42.78933, 2.88, None),
        (-95.81122, 1.5, (1.755, 52.3)),
        (95.81122, 2.6, None),
        (-57.21453, 1.5, (1.7725, 49.6)),  # 10
        (45.10341, 3.196, (1.80809, 22.7)),
        (-332.69479, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (25.99484, 3.973, (1.59201, 67)),
        (0.0, 14.392, None),  # 15
        (125.51396, 1.5, (2.00069, 25.5)),
        (23.07932, 3.872, (1.49782, 82.6)),
        (-67.48646, 2.834, None),
        (98.90402, 2.608, (1.80194, 26.4)),
        (-98.90402, d20, None),  # 20
        (-66.56598, 2.765, (1.85895, 22.7)),
        (-32.4798, 4.143, None),
        (-26.59956, 1.5, (1.7725, 49.6)),
        (105.53899, d24, None),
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
