"""US10310235B2/embodiment-2: miniature camera lens, 5 elements, 5.903 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 5.903 / 2.6
HALF_FIELD = 23.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.46993, 0.737, (1.5439, 55.95)),
    (-98.45632, 0.063, None),
    (-57.96307, 0.223, (1.6614, 20.41)),
    (2.87393, 0.689, None),  # 5
    (4.98697, 0.259, (1.6614, 20.41)),
    (9.79851, 0.665, None),
    (-900.89018, 0.233, (1.5352, 56.12)),
    (4.1913, 1.027, None),
    (-5.22271, 0.588, (1.5439, 55.95)),  # 10
    (-27.56097, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.011436, -1.3163e-02, 1.7579e-02, -2.3871e-02, 2.1109e-02, -3.4973e-03, -2.0513e-03, -1.2363e-03),
    3: (0.0, 2.4519e-02, 3.433e-03, 3.3228e-02, -1.3965e-02, -1.1899e-02, -2.054e-02, 1.5998e-02),
    4: (0.0, 4.4119e-02, 1.127e-02, 1.3162e-02, -1.058e-02, -1.0368e-02, -9.3558e-03, 1.2552e-02),
    5: (5.8105, -8.3275e-04, 6.0402e-02, -3.5153e-02, -7.2855e-02, 5.5462e-02, 1.205e-01, -8.7796e-02),
    6: (-12.778, -1.9899e-02, -1.883e-03, 2.2533e-03, 2.2205e-02, 1.7718e-02, 1.2573e-02, -1.864e-02),
    7: (-134.34, -3.407e-02, 2.29e-02, -5.0328e-02, 5.5876e-02, 4.727e-02, -3.529e-02, 4.9808e-03),
    8: (-79830000.0, -2.912e-01, 1.759e-02, 9.4376e-03, -1.2225e-02, 4.3408e-02, -1.8149e-02, -7.3863e-03),
    9: (-31.306, -1.7406e-01, 4.2946e-02, 2.0257e-02, 1.8057e-03, -7.3572e-03, 1.8129e-03, -1.7198e-04),
    10: (4.0844, -5.4373e-02, 1.5824e-02, -1.4311e-03, -5.2212e-04, 1.9064e-04, 5.3495e-05, -1.5082e-05),
    11: (-755.24, -8.6772e-02, 2.1463e-02, -5.2992e-03, 8.5587e-04, -8.9638e-06, -5.519e-05, 9.4257e-06),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
