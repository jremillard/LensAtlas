"""US12627890B1/example-6: zoom lens, 18 elements, 28.85 to 58.21 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d28, d30, d32, d33
    1: (28.85, 2.91, 36.865, 0.8, 11.53, 4.67, 10.35, 23.82, 0.0151),
    2: (40.0, 2.91, 28.415, 26.04, 6.66, 4.02, 8.33, 30.3, -0.020116),
    3: (58.21, 2.91, 20.38, 40.44, 1.53, 2.03, 10.64, 42.01, -0.0142),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -1.23078e-05, 1.26399e-07, -4.96586e-10, 1.54255e-12, -1.96073e-15, 5.6651e-18),
    9: (0.0, -1.81765e-05, 9.70686e-08, -3.17412e-10, 4.32145e-13, 0.0, 0.0),
    27: (0.0, -1.35255e-05, 1.8343e-08, -3.65268e-11, 0.0, 0.0, 0.0),
    28: (0.0, 1.58204e-05, -2.71396e-08, 5.72013e-11, -1.3767e-13, 0.0, 0.0),
    29: (0.0, 8.82427e-06, -2.99427e-08, 3.50007e-11, 0.0, 0.0, 0.0),
    30: (0.0, 5.20084e-06, -7.46278e-09, -9.14315e-12, -7.66647e-15, 0.0, 0.0),
    31: (0.0, 2.3166e-06, 1.6784e-09, -4.20465e-13, 1.02891e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d28, d30, d32, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (600.0, 2.0, (1.86966, 20)),  # 1
        (246.421, 7.0, (1.59282, 68.6)),
        (-458.76, 0.25, None),
        (50.0, 5.14, (1.76385, 48.5)),
        (64.789, d5, None),  # 5
        (25.398, 1.35, (1.83481, 42.7)),
        (14.515, 8.5, None),
        (569.895, 1.0, (1.76802, 49.2)),
        (38.374, 4.24, None),
        (-25.327, 0.95, (1.48749, 70.4)),  # 10
        (39.092, 3.94, (2.001, 29.1)),
        (-51.083, 3.0, None),
        (-21.778, 0.9, (1.85478, 24.8)),
        (-28.52, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (38.385, 2.96, (1.85108, 40.1)),
        (200.0, 0.2, None),
        (33.679, 4.3, (1.437, 95.1)),
        (-106.401, 0.9, (1.73037, 32.2)),
        (45.707, 1.72, None),  # 20
        (27.42, 0.9, (2.0033, 28.3)),
        (16.973, 5.02, (1.497, 81.6)),
        (95.292, 0.2, None),
        (84.335, 5.39, (1.437, 95.1)),
        (-22.566, 0.9, (1.7433, 49.2)),  # 25
        (478.431, 0.2, None),
        (37.41, 6.25, (1.85108, 40.1)),
        (-29.596, d28, None),
        (85.931, 0.9, (1.85135, 40.1)),
        (22.019, d30, None),  # 30
        (39.595, 2.92, (1.59201, 67)),
        (60.0, d32, None),
        (0.0, d33, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
