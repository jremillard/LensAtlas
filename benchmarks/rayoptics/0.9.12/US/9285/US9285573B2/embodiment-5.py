"""US9285573B2/embodiment-5: zoom lens, 14 elements, 4.645 to 43.624 mm, f/3.21 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27
    1: (4.6449, 3.20683, 42.63, 0.3, 17.5838, 0.9587, 2.1, 2.846, 0.768207),
    2: (14.2407, 4.23507, None, 8.408, 5.6751, 2.5673, 1.6426, 6.1185, 0.772054),
    3: (43.6245, 5.83306, None, 15.7445, 0.4137, 4.5, 8.2315, 3.5372, 0.749405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -4.00321e-04, 4.9817e-05, -1.89114e-06, 3.10475e-08, -1.99601e-10, 0.0),
    8: (0.0, -6.99056e-04, 3.31724e-05, 3.05555e-06, -3.30343e-07, 1.83075e-08, -4.71629e-10),
    9: (0.0, -5.0154e-06, 1.33919e-05, -1.84607e-06, 1.72431e-07, -6.04585e-09, 7.25462e-11),
    14: (0.0, -2.48823e-05, 8.72076e-05, -2.47595e-05, 5.77557e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.00098e-03, 7.10112e-05, -3.23801e-06, 8.13026e-07, 2.13081e-07, -2.40496e-08),
    23: (0.0, 1.04453e-04, 9.0678e-06, -7.08667e-08, -1.91277e-08, 0.0, 0.0),
    24: (0.0, -5.17281e-05, -1.07031e-06, -7.28533e-07, 2.51487e-09, 0.0, 0.0),
    25: (0.0, 1.61721e-05, -1.47876e-05, -3.5472e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.0906, 0.65, (1.84666, 23.8)),  # 1
        (19.4959, 0.01, (1.56732, 42.8)),
        (19.4959, 2.4488, (1.497, 81.6)),
        (108.7298, 0.15, None),
        (21.7874, 1.9348, (1.8042, 46.5)),  # 5
        (107.2676, d6, None),
        (226.2122, 0.3, (1.8047, 41)),
        (5.3132, 3.759, None),
        (-11.3895, 0.4, (1.772, 50)),
        (-86.5708, 0.15, None),  # 10
        (26.7274, 1.0759, (1.94595, 18)),
        (-43.4824, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.3948, 2.2646, (1.51845, 70)),
        (-22.4041, 0.5581, None),  # 15
        (6.6321, 2.1153, (1.744, 44.7)),
        (-8.0446, 0.01, (1.56732, 42.8)),
        (-8.0446, 0.3, (1.90366, 31.3)),
        (4.3776, 1.2841, None),
        (17.4951, 0.9439, (1.497, 81.6)),  # 20
        (-38.8186, d21, None),
        (-45.429, 0.3, (1.90715, 35.4)),
        (45.429, d23, None),
        (13.4283, 1.6801, (1.772, 50)),
        (164.0972, d25, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
