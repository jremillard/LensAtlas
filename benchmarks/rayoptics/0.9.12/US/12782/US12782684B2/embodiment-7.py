"""US12782684B2/embodiment-7: telephoto lens, 4 elements, 22.366 mm, f/3.92. RayOptics 0.9.12.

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
EPD = 22.366 / 3.92
HALF_FIELD = 9.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.389, 2.27, (1.497, 81.6)),
    (373.62, 1.735, None),
    (-11.879, 0.988, (1.615, 26)),
    (7.139, 1.15, None),  # 5
    (-16.901, 0.916, (1.661, 20.4)),
    (-6.454, 0.65, None),
    (-21.86, 0.8, (1.544, 56)),
    (42.575, 5.0, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 5.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.12e-03, 1.17e-03, -5.02e-04, 2.97e-04, -1.07e-04, 2.01e-05, -1.48e-06, 0.0, 0.0),
    5: (0.0, -6.78e-03, 1.36e-03, -1.17e-03, 8.46e-04, -3.44e-04, 7.05e-05, -5.47e-06, 0.0, 0.0),
    6: (0.0, -2.26e-03, 4.36e-03, -4.53e-03, 2.05e-03, -5.2e-04, 5.74e-05, 0.0, 0.0, 0.0),
    7: (0.0, -4.14e-03, 1.01e-02, -1.43e-02, 1.32e-02, -8.53e-03, 3.62e-03, -9.54e-04, 1.42e-04, -9.02e-06),
    8: (0.0, -1.98e-02, 3.97e-03, -1.91e-03, 3.77e-04, -4.88e-05, 6.38e-06, 0.0, 0.0, 0.0),
    9: (0.0, -1.66e-02, 4.24e-03, -2.2e-03, 7.53e-04, -1.47e-04, 1.25e-05, 0.0, 0.0, 0.0),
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
