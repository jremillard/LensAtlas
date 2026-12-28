"""US12572002B2/table-3: zoom lens, 20 elements, 24.72 to 280 mm, f/4.12 to 6.49. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d31, d34
    1: (24.72, 4.12, 37.29, 1.33, 27.6, 13.67, 7.79, 7.28, 13.49),
    2: (87.83, 5.4, 13.84, 35.55, 13.52, 5.46, 2.15, 12.93, 49.18),
    3: (280.0, 6.49, 4.42, 71.95, 1.5, 1.77, 1.5, 13.57, 65.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -9.56903e-06, 1.26358e-07, 6.11715e-10, -2.29266e-12, 5.49746e-15),
    25: (0.0, 1.45787e-05, 1.29156e-07, 3.256e-10, 1.99326e-12, -9.32881e-15),
}  # fmt: skip


def rows(d5, d12, d23, d28, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (148.153, 2.4, (1.90366, 31.3)),  # 1
        (83.577, 7.79, (1.497, 81.5)),
        (-490.175, 0.15, None),
        (80.287, 6.18, (1.497, 81.5)),
        (796.131, d5, None),  # 5
        (-3122.129, 1.75, (1.76385, 48.5)),
        (27.84, 5.7, None),
        (-75.75, 1.4, (1.62299, 58.2)),
        (29.61, 4.42, (1.89286, 20.4)),
        (648.455, 1.9, None),  # 10
        (-51.882, 1.2, (1.8515, 40.8)),
        (-624.426, d12, None),
        (35.434, 2.93, (1.91082, 35.3)),
        (-266.163, 2.0, None),
        (0.0, 0.4, None),  # 15: stop
        (33.105, 3.37, (1.6398, 34.5)),
        (-79.195, 1.0, (2.001, 29.1)),
        (34.317, 1.0, None),
        (31.58, 1.0, (2.00069, 25.5)),
        (20.327, 3.84, (1.56732, 42.8)),  # 20
        (-76.058, 1.74, None),
        (-30.079, 1.0, (2.00069, 25.5)),
        (-155.512, d23, None),
        (-74.31, 3.44, (1.58313, 59.4)),
        (-34.273, 0.2, None),  # 25
        (39.846, 1.3, (1.85478, 24.8)),
        (34.988, 8.87, (1.497, 81.5)),
        (-25.036, d28, None),
        (64.769, 3.33, (1.92286, 18.9)),
        (180.862, 1.5, (1.85026, 32.3)),  # 30
        (26.561, d31, None),
        (-34.248, 1.5, (1.7725, 49.6)),
        (107.284, 4.37, (1.8081, 22.8)),
        (-68.045, d34, None),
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
