"""US10302921B2/example-2: zoom lens, 21 elements, 9.14 to 168.679 mm, f/2.92 to 4.68. RayOptics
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
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d25, d29, d33, d37
    1: (9.14, 2.92024, 41.1653, 1.116, 39.2184, 26.5397, 1.4, 2.4482, 0.6975, 0.69558),
    2: (39.2679, 4.19501, None, 27.765, 16.0845, 10.3248, 6.5242, 5.6836, 5.0376, 0.663304),
    3: (168.6786, 4.68004, None, 51.0844, 1.5, 2.0, 4.3458, 11.8028, 0.6869, 0.689692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (3.11214, 1.03212e-04, -1.31145e-06, 1.23002e-08, -2.7909e-11, 0.0),
    10: (0.0, 6.91586e-05, -1.35742e-06, 1.23152e-08, -3.90378e-11, 0.0),
    14: (0.865812, -4.64753e-05, 1.29015e-08, -5.80993e-09, 5.71598e-11, -4.6971e-13),
    15: (0.0, -1.62558e-05, 3.5781e-07, -3.56827e-09, 3.35366e-11, 9.45027e-14),
    24: (0.0, -5.19668e-05, -1.43251e-06, 4.4256e-08, -6.32611e-10, -5.93428e-21),
    25: (0.0, -3.12527e-05, -1.54883e-06, 4.68541e-08, -6.31412e-10, 0.0),
    26: (0.0, 2.407e-06, -2.68502e-07, 1.30694e-08, -1.59341e-10, -3.94376e-13),
    30: (0.0, -1.72449e-05, 6.24338e-07, -1.10034e-08, 3.99473e-11, -1.4244e-14),
    31: (0.0, -3.75306e-05, 5.73499e-07, -1.0357e-08, 3.39158e-11, 3.30389e-20),
}  # fmt: skip


def rows(d6, d12, d13, d25, d29, d33, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.0322, 1.5, (1.90366, 31.3)),  # 1
        (48.9183, 0.005, (1.56732, 42.8)),
        (48.9183, 7.07, (1.59282, 68.6)),
        (2233.0233, 0.15, None),
        (47.7291, 4.75, (1.59282, 68.6)),  # 5
        (205.6656, d6, None),
        (970.4098, 1.0, (1.95375, 32.3)),
        (15.0516, 7.44, None),
        (-25.0812, 1.2, (1.80525, 40.9)),
        (64.0641, 0.32, None),  # 10
        (40.8756, 3.54, (1.94595, 18)),
        (-66.9438, d12, None),
        (0.0, d13, None),  # 13: stop
        (14.0268, 4.6, (1.77182, 49.6)),
        (300.0, 0.84, None),  # 15
        (17.1666, 4.4, (1.497, 81.6)),
        (-13.9769, 0.005, (1.56732, 42.8)),
        (-13.9769, 0.5, (1.883, 40.8)),
        (11.5068, 2.04, None),
        (18.9349, 3.35, (1.55032, 75.5)),  # 20
        (-19.0431, 0.005, (1.56732, 42.8)),
        (-19.0431, 0.5, (1.84666, 23.8)),
        (-37.1808, 1.31, None),
        (35.167, 1.79, (1.6882, 31.1)),
        (2000.0, d25, None),  # 25
        (67.7194, 2.76, (1.6882, 31.1)),
        (-17.4697, 0.005, (1.56732, 42.8)),
        (-17.4697, 0.5, (1.8042, 46.5)),
        (14.9709, d29, None),
        (49.6309, 4.65, (1.80525, 40.9)),  # 30
        (-28.9089, 2.1, None),
        (-15.6975, 0.8, (1.94595, 18)),
        (-43.2539, d33, None),
        (-45.1849, 3.5, (1.80518, 25.5)),
        (-18.6568, 7.17, None),  # 35
        (0.0, 2.3, (1.5168, 64.2)),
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
