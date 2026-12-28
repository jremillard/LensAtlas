"""US12578557B2/example-5: zoom lens, 14 elements, 103.16 to 387.89 mm, f/4.64 to 7.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d13, d18, d20, d23
    1: (103.16, 4.64, 11.84, 2.11, 61.57, 29.18, 13.6, 15.98),
    2: (216.79, 6.5, 5.7, 61.24, 37.67, 15.57, 16.18, 50.92),
    3: (387.89, 7.3, 3.19, 114.6, 27.84, 1.86, 27.63, 63.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.85519e-07, 4.19594e-09, -4.15125e-11, 2.0656e-13, -3.86264e-16),
}  # fmt: skip


def rows(d3, d13, d18, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.418, 1.5, (1.883, 40.8)),  # 1
        (63.666, 8.74, (1.497, 81.5)),
        (-833.69, d3, None),
        (-106.403, 1.0, (1.59022, 30.1)),
        (-64.25, 1.1, (1.72916, 54.7)),  # 5
        (29.236, 4.74, (1.762, 40.1)),
        (79.904, 1.26, None),
        (94.393, 4.99, (1.76182, 26.5)),
        (-71.324, 0.15, None),
        (90.907, 5.93, (1.497, 81.5)),  # 10
        (-45.508, 1.25, (2.0509, 26.9)),
        (896.67, 1.06, None),
        (0.0, d13, None),  # 13: stop
        (126.596, 1.3, (2.0509, 26.9)),
        (52.713, 7.76, (1.58313, 59.4)),  # 15
        (-72.568, 0.15, None),
        (67.589, 3.92, (1.72916, 54.7)),
        (-1930.147, d18, None),
        (509.219, 1.15, (1.53775, 74.7)),
        (28.124, d20, None),  # 20
        (-57.869, 6.04, (1.5927, 35.3)),
        (-22.224, 1.6, (1.497, 81.5)),
        (-4514.292, d23, None),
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
