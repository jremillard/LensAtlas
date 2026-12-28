"""US9778439B2/embodiment-4: miniature camera lens, 3 elements, 1.944 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 2399.6
STOP = 1
EPD = 1.944 / 2.2
HALF_FIELD = 42.963

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02172, None),  # 1: stop
    (1.411, 0.6456, (1.544, 56.09)),
    (-1.64978, 0.26887, None),
    (-0.36295, 0.19067, (1.642, 22.46)),
    (-0.54441, 0.02, None),  # 5
    (1.37712, 0.79205, (1.544, 56.09)),
    (1.93843, 0.10424, None),
    (0.0, 0.17597, (1.517, 64.13)),
    (0.0, 0.54389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1110676, -2.764018e-01, 1.655587e+00, -2.881177e+01, 1.772338e+02, -2.727327e+02, -3.097501e+03, 1.85978e+04, -3.703737e+04, 1.898894e+04),
    3: (-49.13818, -2.098059e+00, 1.216481e+01, -1.004569e+02, 5.751315e+02, -1.861729e+03, 3.084805e+03, -2.061909e+03, 1.261382e+01, -1.074422e+01),
    4: (-3.233806, -3.59249e+00, 2.454375e+01, -4.383268e+01, -9.158487e+01, 7.369234e+02, -2.249369e+03, 3.934874e+03, -3.517272e+03, 1.076593e+03),
    5: (-2.778199, -1.730798e+00, 1.653273e+01, -7.238981e+01, 3.081984e+02, -9.169796e+02, 1.555735e+03, -1.352941e+03, 5.279047e+02, -1.136961e+02),
    6: (-59.22462, -2.101008e-01, 1.472199e+00, -1.414633e+01, 6.738621e+01, -1.960705e+02, 3.506094e+02, -3.640651e+02, 1.887264e+02, -3.16423e+01),
    7: (-5.226612, -3.899924e-01, 7.525561e-01, -1.273214e+00, 1.386173e+00, -9.53105e-01, 3.83007e-01, -8.048162e-02, 8.211851e-03, -9.796242e-04),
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
