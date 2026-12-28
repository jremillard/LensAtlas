"""US12560782B2/embodiment-3: wide-angle lens, 7 elements, 4.503 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.503 / 1.8
HALF_FIELD = 50.295

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.1884, 0.65, (1.777, 49.6)),  # 1
    (4.5162, 5.1326, None),
    (-3.2754, 1.4695, (1.722, 30.7)),
    (-6.1331, 0.1, None),
    (6.9693, 2.5463, (1.699, 27.9)),  # 5
    (-28.5661, 0.5409, None),
    (-19.2482, 0.8799, (1.559, 65.5)),
    (-10.0461, 0.0, None),
    (0.0, 0.3, None),  # 9: stop
    (8.7504, 2.8431, (1.609, 57.8)),  # 10
    (-4.4919, 0.65, (1.753, 26.1)),
    (7.6962, 0.1, None),
    (9.9616, 1.5838, (1.648, 53.5)),
    (-9.5299, 2.7218, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 3.6292, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.37253, 2.81547e-03, -1.273e-04, 1.4053e-06, -7.30335e-08),
    4: (-2.5716, 2.461e-03, -2.23332e-05, -1.41928e-06, 0.0),
    5: (-0.268985, -6.51837e-05, 2.7552e-05, -3.23353e-07, 0.0),
    6: (-55.8542, -8.20675e-05, 5.79077e-05, -7.82116e-07, 0.0),
    13: (0.0, 3.68914e-04, 3.20447e-05, -1.32687e-07, 0.0),
    14: (0.0, 1.04387e-03, 3.14249e-05, 1.64455e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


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
# From surface 14, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
