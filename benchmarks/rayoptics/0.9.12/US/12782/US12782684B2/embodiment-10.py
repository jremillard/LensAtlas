"""US12782684B2/embodiment-10: telephoto lens, 4 elements, 22.363 mm, f/4.04. RayOptics 0.9.12.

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
EPD = 22.363 / 4.04
HALF_FIELD = 9.015

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.489, 2.298, (1.497, 81.6)),
    (0.0, 1.595, None),
    (-18.0, 1.05, (1.615, 26)),
    (5.774, 1.14, None),  # 5
    (16.508, 1.2, (1.661, 20.4)),
    (-22.796, 0.4, None),
    (-19.081, 0.682, (1.544, 56)),
    (68.381, 9.735, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -7.21e-03, 1.59e-03, -7.01e-04, 3.2e-04, -9.64e-05, 1.64e-05, -1.17e-06, 0.0, 0.0),
    5: (0.0, -7.67e-03, 2.11e-03, -1.17e-03, 7.36e-04, -3.34e-04, 8.35e-05, -8.33e-06, 0.0, 0.0),
    6: (0.0, 5.9e-03, 6.32e-03, -8.28e-03, 8.02e-03, -5.04e-03, 2.01e-03, -4.94e-04, 6.88e-05, -4.16e-06),
    7: (0.0, -1.06e-03, 1.55e-02, -1.91e-02, 1.75e-02, -1.01e-02, 3.64e-03, -8.05e-04, 1.03e-04, -5.73e-06),
    8: (0.0, -3.42e-02, 1.14e-02, -1.11e-02, 8.73e-03, -4.1e-03, 9.65e-04, -8.62e-05, 0.0, 0.0),
    9: (0.0, -2.43e-02, 3.33e-03, -1.2e-03, 6.98e-04, -3.42e-04, 8.48e-05, -8.17e-06, 0.0, 0.0),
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
