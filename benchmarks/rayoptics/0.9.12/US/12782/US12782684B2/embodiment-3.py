"""US12782684B2/embodiment-3: telephoto lens, 4 elements, 22.35 mm, f/3.92. RayOptics 0.9.12.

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
EPD = 22.35 / 3.92
HALF_FIELD = 9.025

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.311, 2.4, (1.497, 81.6)),
    (392.098, 1.629, None),
    (-9.924, 0.981, (1.614, 25.9)),
    (8.13, 1.0, None),  # 5
    (-14.833, 0.95, (1.661, 20.4)),
    (-6.254, 0.6, None),
    (-16.745, 0.95, (1.544, 56)),
    (82.133, 9.587, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -5.61e-03, 1.13e-03, -4.81e-04, 2.97e-04, -1.09e-04, 2.01e-05, -1.46e-06, 0.0, 0.0),
    5: (0.0, -7.15e-03, 1.16e-03, -1.13e-03, 8.57e-04, -3.42e-04, 6.64e-05, -4.86e-06, 0.0, 0.0),
    6: (0.0, -2.43e-03, -2.87e-04, -4.26e-04, 1.84e-04, -6.64e-05, 9.74e-06, 0.0, 0.0, 0.0),
    7: (0.0, -3.52e-03, 5.77e-04, -2.01e-04, -6.22e-05, 3.8e-05, -1.61e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -1.94e-02, 3.73e-04, 1.31e-03, -8.98e-04, 2.33e-04, -2.27e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.45e-02, 2.3e-03, -6.65e-04, 1.41e-04, -1.63e-05, 6.94e-07, 0.0, 0.0, 0.0),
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
