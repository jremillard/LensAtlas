"""US8164674B2/example-5: zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04205, 2.90925, 40.35, 0.3, 13.59226, 2.1643, 3.39705, 0.38638),
    2: (15.62604, 5.05429, None, 7.93153, 6.47536, 12.54888, 1.28671, 0.41495),
    3: (48.60895, 6.0, None, 19.58684, 0.2104, 16.67265, 2.48187, 0.42959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.4255e-05, -1.6024e-07, 1.0292e-08, 0.0, 0.0),
    3: (0.0, 7.0692e-06, -7.0296e-11, 2.8247e-10, -3.3634e-12, 0.0),
    4: (0.0, -2.2158e-04, 1.5111e-05, -7.2165e-07, 1.5107e-08, -1.26e-10),
    5: (0.0, 1.709e-05, 1.7653e-05, -1.7011e-07, 1.7201e-09, -1.1848e-09),
    8: (0.0, -3.9027e-04, -4.2746e-06, -2.0925e-07, 1.1892e-08, 2.1801e-10),
    10: (0.0, -3.4649e-04, 2.1064e-05, 1.581e-09, 7.0622e-07, -5.8766e-09),
    11: (0.0, 1.0885e-03, 6.2072e-05, -1.04e-07, 1.5818e-06, -2.9358e-08),
    15: (0.2108, 2.3022e-04, -4.0382e-06, -1.795e-07, 0.0, 0.0),
    16: (-12.6934, 4.3373e-06, -1.5709e-05, 8.3094e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.8392, 3.8776, (1.7432, 49.34)),  # 1
        (-30.5816, 0.1003, (1.63399, 23.39)),
        (-167.1533, d3, None),
        (329.0172, 0.8, (1.85135, 40.1)),
        (6.5764, 2.779, None),  # 5
        (-97.9563, 1.3767, (1.94595, 17.98)),
        (-14.3002, 0.7, (1.7432, 49.34)),
        (118.7316, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.746, 2.3447, (1.59201, 67.02)),  # 10
        (-22.1152, 0.101, None),
        (6.4846, 1.666, (1.497, 81.54)),
        (-6.8683, 0.5715, (1.62004, 36.26)),
        (3.2402, d14, None),
        (21.916, 2.9514, (1.52542, 55.78)),  # 15
        (-13.2543, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
