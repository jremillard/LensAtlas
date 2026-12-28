"""US12782684B2/embodiment-9: telephoto lens, 4 elements, 22.373 mm, f/3.92. RayOptics 0.9.12.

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
EPD = 22.373 / 3.92
HALF_FIELD = 9.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.2, 2.27, (1.487, 70.4)),
    (2506.644, 1.723, None),
    (-9.109, 0.997, (1.614, 25.9)),
    (7.106, 1.1, None),  # 5
    (-169.209, 0.95, (1.66, 20.4)),
    (-10.05, 0.6, None),
    (30.621, 0.87, (1.544, 56)),
    (11.883, 2.42, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 7.857, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.21e-03, 1.2e-03, -4.68e-04, 2.96e-04, -1.09e-04, 2e-05, -1.45e-06, 0.0, 0.0),
    5: (0.0, -7.24e-03, 1.54e-03, -1.16e-03, 8.59e-04, -3.41e-04, 6.66e-05, -5.03e-06, 0.0, 0.0),
    6: (0.0, 1.12e-04, -2.12e-05, -3.96e-04, 1.92e-04, -6.66e-05, 8.84e-06, 0.0, 0.0, 0.0),
    7: (0.0, -2.13e-03, 9.54e-04, -2.09e-04, -5.69e-05, 3.62e-05, -1.55e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -1.96e-02, 5.4e-04, 1.29e-03, -8.66e-04, 2.37e-04, -2.3e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.6e-02, 2.12e-03, -6.15e-04, 1.51e-04, -1.62e-05, 4.28e-07, 0.0, 0.0, 0.0),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
