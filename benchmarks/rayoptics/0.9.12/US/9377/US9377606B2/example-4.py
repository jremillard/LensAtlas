"""US9377606B2/example-4: zoom lens, 15 elements, 12.66 to 18.24 mm, f/4.64 to 5.44. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d21, d23, d25, d28
    1: (12.66, 4.64, 47.11, 12.55, 1.0, 5.56, 0.6, 30.88),
    2: (16.37, 5.16, 39.79, 4.68, 1.46, 4.55, 0.57, 36.91),
    3: (18.24, 5.44, 36.76, 1.96, 1.51, 3.94, 0.53, 40.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -6.29028e-06, -3.11309e-08, -1.05016e-10, 5.20437e-14, -3.03565e-15),
    25: (-0.475949, -3.82214e-05, -5.08157e-07, -7.83186e-09, 1.2299e-10, -7.47246e-13),
    28: (0.0, 5.68874e-05, 1.239e-07, 1.4062e-08, -1.4226e-10, 7.39419e-13),
}  # fmt: skip


def rows(d10, d21, d23, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.995, 2.0, (1.48749, 70.2)),  # 1
        (20.525, 0.2, None),
        (20.525, 2.2, (1.52996, 55.8)),
        (13.319, 15.44, None),
        (-431.645, 0.9, (1.804, 46.6)),  # 5
        (12.788, 4.23, None),
        (-27.672, 0.8, (1.43875, 94.9)),
        (-50.804, 0.15, None),
        (25.46, 3.01, (1.8, 29.8)),
        (-7092.378, d10, None),  # 10
        (-58.261, 1.43, (1.48749, 70.2)),
        (-29.878, 1.44, None),
        (25.253, 0.8, (1.91082, 35.3)),
        (10.706, 3.96, (1.59551, 39.2)),
        (-34.577, 2.22, None),  # 15
        (0.0, 2.13, None),  # 16: stop
        (-24.628, 0.8, (1.83481, 42.7)),
        (15.303, 3.44, (1.65844, 50.9)),
        (-25.557, 0.19, None),
        (27.141, 4.62, (1.497, 81.5)),  # 20
        (-17.792, d21, None),
        (-38.831, 0.6, (1.6516, 58.5)),
        (79.759, d23, None),
        (-121.211, 1.2, (1.52996, 55.8)),
        (378.042, d25, None),  # 25
        (113.565, 0.8, (1.91082, 35.3)),
        (23.771, 4.3, (1.55332, 71.7)),
        (-22.352, d28, None),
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
