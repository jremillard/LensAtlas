"""US12411309B2/embodiment-1: camera lens, 6 elements, 15.378 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 15.378 / 1.6
HALF_FIELD = 17.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -11.331, None),  # 1: stop
    (32.916, 4.0, (1.8017, 40.63)),
    (20.326, 7.381, None),
    (20.0, 4.0, (1.6204, 60.37)),
    (-20.0, 0.07, None),  # 5
    (9.966, 3.479, (1.6204, 60.37)),
    (-63.805, 0.0, None),
    (-63.805, 3.286, (1.7552, 27.55)),
    (7.08, 1.157, None),
    (11.797, 2.06, (1.7995, 42.25)),  # 10
    (28.359, 2.489, None),
    (-11.067, 1.2, (1.5806, 60.08)),
    (-61.773, 0.5, None),
    (0.0, 0.5, (1.5233, 54.52)),
    (0.0, 0.9, None),  # 15
    (0.0, 0.5, (1.5168, 64.17)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (15.535, -1.5916e-04, -1.165e-06, 7.0513e-08, -3.9764e-09, 1.2477e-10, -2.3456e-12, 2.3156e-14, -9.4202e-17, 0.0),
    3: (5.5114, -1.4318e-04, -2.5156e-06, 3.4268e-07, -2.6001e-08, 1.1316e-09, -2.722e-11, 2.7022e-13, 1.1422e-15, -3.1389e-17),
    12: (4.3009, -2.8584e-03, 9.23e-05, 3.3162e-06, -1.8944e-06, 3.1786e-07, -3.0783e-08, 1.7802e-09, -5.6882e-11, 7.8442e-13),
    13: (140.51, -3.1288e-03, 6.3162e-05, 1.3332e-05, -3.4145e-06, 4.29e-07, -3.2315e-08, 1.4577e-09, -3.6217e-11, 3.8169e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
