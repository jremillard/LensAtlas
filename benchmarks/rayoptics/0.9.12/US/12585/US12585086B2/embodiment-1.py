"""US12585086B2/embodiment-1: camera lens, 4 elements, 11.344 mm, f/5.17. RayOptics 0.9.12.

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
EPD = 11.344 / 5.17
HALF_FIELD = 28.085

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -9.554, None),  # 1: stop
    (3.8, 1.534, (1.4969, 81.52)),
    (2.553, 11.074, None),
    (11.293, 1.824, (1.6192, 63.85)),
    (-7.641, 0.862, None),  # 5
    (-22.804, 1.893, (1.804, 76.62)),
    (-6.117, 0.0, None),
    (-6.117, 2.998, (1.6989, 30.05)),
    (24.974, 8.834, None),
    (0.0, 0.9, (1.5168, 64.21)),  # 10
    (0.0, 0.081, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.53067, -1.5941e-03, 8.5255e-06, -1.3595e-05, 7.5269e-07, -1.7538e-08, 1.1111e-10),
    3: (-0.61143, -2.7294e-03, 5.0415e-05, -7.0192e-05, 6.1402e-06, -2.5268e-07, 2.212e-09),
    4: (-1.7096, -1.7174e-04, 9.6406e-06, 7.1006e-09, 5.4168e-07, -9.3055e-08, 5.7578e-09),
    5: (-3.1265, -4.0643e-04, 3.9021e-05, -8.1945e-06, 1.9513e-06, -2.08e-07, 9.1076e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
