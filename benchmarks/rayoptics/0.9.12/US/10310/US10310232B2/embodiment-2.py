"""US10310232B2/embodiment-2: miniature camera lens, 7 elements, 4.07 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.07 / 1.78
HALF_FIELD = 40.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.374, None),  # 1: stop
    (2.03, 0.568, (1.5441, 56.12)),
    (6.154, 0.042, None),
    (4.06, 0.389, (1.651, 21.51)),
    (3.116, 0.56, None),  # 5
    (-5.049, 0.217, (1.6422, 22.41)),
    (-8.281, 0.04, None),
    (7.082, 0.475, (1.5441, 56.12)),
    (188.177, 0.487, None),
    (-16.635, 0.79, (1.7465, 56.12)),  # 10
    (-1.453, 0.032, None),
    (-4.66, 0.431, (1.7513, 29.91)),
    (-17.012, 0.343, None),
    (-3.258, 0.3, (1.5352, 56.12)),
    (2.197, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12836, 1.0098e-02, 7.6162e-03, -1.9839e-03, 9.357e-04, 1.6387e-03, 6.6689e-04, -6.8847e-04),
    3: (-99.904, -4.1944e-03, -1.5678e-03, 5.5856e-03, 5.4539e-04, -3.8192e-03, -1.2437e-03, 1.4027e-03),
    4: (-25.955, -2.4788e-02, -2.3997e-03, 3.0694e-03, -4.7967e-03, 4.8295e-04, -1.3656e-04, 1.0207e-03),
    5: (-3.7277, -4.874e-03, -8.4904e-03, 1.3282e-03, -2.3378e-03, -1.7811e-03, -1.3481e-03, 3.9504e-03),
    6: (16.679, -5.9275e-03, -4.3659e-02, -2.5403e-02, -1.1341e-03, 2.701e-03, -5.5056e-03, 3.3906e-03),
    7: (23.213, -7.0554e-03, -3.5764e-02, -5.8695e-03, 4.366e-03, 3.226e-03, 6.7001e-04, -1.3209e-03),
    8: (7.345, -6.2948e-02, 1.1162e-02, 3.1666e-03, -4.2756e-04, -2.0057e-04, 9.8796e-05, 3.6227e-05),
    9: (99.708, -6.3497e-02, 2.4773e-03, -4.6791e-04, -1.1336e-03, -2.1696e-04, 2.0749e-04, 1.618e-04),
    10: (-96.199, -3.0826e-02, 2.5644e-03, 1.6699e-03, -1.2469e-03, -1.3193e-04, 3.381e-05, 9.6975e-06),
    11: (-3.8811, -4.9251e-02, 1.6508e-02, -7.0346e-04, -2.1989e-04, -3.7533e-05, 6.401e-06, -2.1808e-06),
    12: (1.7425, -8.3021e-03, 3.726e-04, 9.8972e-05, 1.0238e-05, 3.5546e-06, 9.1915e-07, 5.0882e-08),
    13: (-17.285, -1.1485e-02, 3.0431e-04, 4.9265e-05, 3.0632e-06, -9.7695e-07, -2.3835e-08, 7.752e-08),
    14: (-0.18248, 3.0894e-03, 2.6713e-03, 1.9768e-05, -1.5743e-05, -1.0029e-06, 3.6624e-09, 1.2581e-08),
    15: (-13.176, -2.1817e-02, 3.7194e-03, -4.4377e-04, 2.0848e-05, 8.0088e-07, -1.0758e-08, -6.5764e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
