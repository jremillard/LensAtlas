"""US12235424B2/example-2: zoom lens, 19 elements, 24.768 to 67.76 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d25, d29, d31, d35, d37
    1: (24.7679, 2.91811, 41.131, 1.5, 27.1535, 5.6683, 2.0, 11.6644, 21.4239, 1.038723),
    2: (40.5351, 2.918, None, 12.7948, 11.7527, 2.2966, 2.396, 13.2472, 32.4223, 1.029291),
    3: (67.7598, 2.91815, None, 27.4909, 1.5, 1.0, 3.1768, 15.8957, 44.346, 0.950152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-0.233733, -2.66671e-06, 1.96406e-08, -8.53231e-11, 2.50664e-13, -2.99699e-16),
    10: (-0.856855, -9.02267e-06, 1.56055e-08, -8.5113e-11, 2.10164e-13, -3.4967e-16),
    28: (-0.510275, 6.75913e-06, 5.35898e-08, 1.62742e-10, -2.04924e-12, 2.18223e-15),
    29: (1.0, 2.50729e-05, 7.02836e-08, 2.78051e-10, -2.03451e-12, 1.31782e-16),
    32: (-0.308091, -6.3484e-05, 3.95886e-07, -1.64875e-09, 4.16609e-12, -5.05923e-15),
    33: (0.296947, -7.1441e-05, 4.01897e-07, -1.70296e-09, 4.15748e-12, -4.65109e-15),
}  # fmt: skip


def rows(d6, d14, d25, d29, d31, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2000.0, 1.7, (1.92286, 20.9)),  # 1
        (214.4231, 0.01, (1.56732, 42.8)),
        (214.4231, 3.3321, (1.8042, 46.5)),
        (862.8512, 0.5, None),
        (71.0359, 6.091, (1.8042, 46.5)),  # 5
        (309.7613, d6, None),
        (98.9867, 1.5, (1.7725, 49.6)),
        (19.348, 12.2228, None),
        (-46.4971, 1.5, (1.772, 50)),
        (106.6396, 0.7704, None),  # 10
        (115.3845, 6.0101, (1.92119, 24)),
        (-71.6924, 4.0833, None),
        (-24.0504, 1.2, (1.497, 81.6)),
        (-34.9567, d14, None),
        (0.0, 1.5, None),  # 15: stop
        (47.6129, 5.0021, (1.92286, 20.9)),
        (-465.2299, 1.3216, None),
        (47.997, 5.6285, (1.497, 81.6)),
        (-90.0132, 0.01, (1.56732, 42.8)),
        (-90.0132, 1.2, (1.92286, 20.9)),  # 20
        (51.7415, 1.2867, None),
        (46.6043, 5.9104, (1.497, 81.6)),
        (-73.0889, 0.8803, None),
        (-48.7469, 1.2, (2.00069, 25.5)),
        (-183.5506, d25, None),  # 25
        (28.214, 9.4252, (1.497, 81.6)),
        (-55.7909, 0.5, None),
        (148.8112, 2.3954, (1.80998, 40.9)),
        (500.0, d29, None),
        (80.9364, 1.0, (1.71999, 50.2)),  # 30
        (28.7555, d31, None),
        (66.8877, 1.5, (1.68948, 31)),
        (29.3995, 2.3281, None),
        (56.5601, 3.4821, (1.92286, 20.9)),
        (2000.0, d35, None),  # 35
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d37, None),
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
