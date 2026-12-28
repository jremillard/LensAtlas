"""US12782684B2/embodiment-6: telephoto lens, 4 elements, 22.363 mm, f/3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.363 / 3.92
HALF_FIELD = 9.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.359, 2.27, (1.497, 81.6)),
    (260.033, 1.723, None),
    (-12.128, 0.997, (1.614, 25.9)),
    (7.038, 1.1, None),  # 5
    (-20.183, 0.95, (1.661, 20.4)),
    (-6.962, 0.6, None),
    (-18.758, 0.87, (1.544, 56)),
    (73.509, 2.42, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 8.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.28e-03, 1.16e-03, -4.79e-04, 2.96e-04, -1.08e-04, 2.01e-05, -1.46e-06, 0.0, 0.0),
    5: (0.0, -7.15e-03, 1.47e-03, -1.15e-03, 8.62e-04, -3.42e-04, 6.64e-05, -4.86e-06, 0.0, 0.0),
    6: (0.0, -1.23e-04, 1.85e-04, -3.72e-04, 1.89e-04, -6.64e-05, 9.74e-06, 0.0, 0.0, 0.0),
    7: (0.0, -2.15e-03, 8.24e-04, -2.27e-04, -5.01e-05, 3.8e-05, -1.61e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -2.02e-02, 2.59e-04, 1.26e-03, -8.82e-04, 2.33e-04, -2.27e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.57e-02, 2.25e-03, -6.55e-04, 1.42e-04, -1.63e-05, 6.94e-07, 0.0, 0.0, 0.0),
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
# From surface 9, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
