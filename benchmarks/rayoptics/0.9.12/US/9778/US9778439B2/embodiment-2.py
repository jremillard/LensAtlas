"""US9778439B2/embodiment-2: miniature camera lens, 3 elements, 3.06 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 3.06 / 2.2
HALF_FIELD = 42.883

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02396, None),  # 1: stop
    (2.23403, 0.98457, (1.544, 56.09)),
    (-2.6579, 0.43781, None),
    (-0.57435, 0.2967, (1.642, 22.46)),
    (-0.85047, 0.03148, None),  # 5
    (2.2304, 1.25686, (1.544, 56.09)),
    (3.1246, 0.16422, None),
    (0.0, 0.27699, (1.517, 64.13)),
    (0.0, 0.85611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.9100856, -9.025521e-02, 2.015539e-01, -1.311326e+00, 2.820832e+00, -3.539744e-01, -1.143912e+01, 2.249583e+01, -1.656673e+01, 3.428072e+00),
    3: (-49.63694, -5.203468e-01, 1.159073e+00, -3.87725e+00, 8.947129e+00, -1.162091e+01, 7.702905e+00, -2.059587e+00, 5.642133e-03, -1.939653e-03),
    4: (-3.251183, -9.385326e-01, 2.558601e+00, -1.794309e+00, -1.603598e+00, 5.021183e+00, -6.153688e+00, 4.351836e+00, -1.573268e+00, 1.943572e-01),
    5: (-2.830111, -4.657463e-01, 1.786277e+00, -3.23244e+00, 5.605032e+00, -6.663977e+00, 4.485671e+00, -1.541404e+00, 2.361306e-01, -2.052556e-02),
    6: (-61.99993, -5.234788e-02, 1.969399e-01, -7.485186e-01, 1.393712e+00, -1.557073e+00, 1.06212e+00, -4.212744e-01, 8.441692e-02, -5.712383e-03),
    7: (-4.519939, -9.924235e-02, 7.795285e-02, -5.4888e-02, 2.475031e-02, -6.94541e-03, 1.122065e-03, -9.302509e-05, 3.673143e-06, -1.768515e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
