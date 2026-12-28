"""US12560782B2/embodiment-2: wide-angle lens, 7 elements, 4.562 mm, f/1.8714. RayOptics 0.9.12.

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
EPD = 4.562 / 1.8714
HALF_FIELD = 50.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.2208, 0.6, (1.777, 49.6)),  # 1
    (4.6587, 4.8374, None),
    (-2.9907, 1.3789, (1.586, 34.7)),
    (-5.2871, 0.1, None),
    (6.7569, 2.6405, (1.608, 28)),  # 5
    (-29.259, 0.6275, None),
    (-18.2154, 1.015, (1.535, 66)),
    (-10.2202, 0.0, None),
    (0.0, 0.3, None),  # 9: stop
    (7.2801, 2.4907, (1.606, 61.3)),  # 10
    (-6.0, 0.6, (1.762, 27.6)),
    (6.0978, 0.1, None),
    (7.0663, 1.9275, (1.623, 60.3)),
    (-10.4315, 2.7218, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 3.8082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.34648, 2.77606e-03, -1.20855e-04, 2.09243e-07, 0.0),
    4: (-2.44187, 2.42651e-03, -2.0045e-05, -1.37096e-06, 0.0),
    5: (-0.242564, -5.40172e-05, 2.86947e-05, 1.94235e-07, 0.0),
    6: (-78.0509, -9.03204e-05, 6.4223e-05, -5.88885e-08, 0.0),
    13: (0.0, 3.37739e-04, 2.8934e-05, -9.00864e-07, 3.40525e-08),
    14: (0.0, 1.09522e-03, 3.44935e-05, -3.86445e-08, 4.16807e-08),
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
