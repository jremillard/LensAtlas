"""US12411309B2/embodiment-3: camera lens, 6 elements, 15.004 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 15.004 / 1.6
HALF_FIELD = 16.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -10.611, None),  # 1: stop
    (41.985, 4.0, (1.8017, 40.63)),
    (28.089, 5.621, None),
    (12.817, 2.282, (1.6204, 60.37)),
    (-32.853, 0.05, None),  # 5
    (9.888, 1.811, (1.6204, 60.37)),
    (200.0, 0.002, None),
    (200.0, 3.103, (1.7552, 27.55)),
    (5.776, 0.251, None),
    (6.55, 2.684, (1.7995, 42.25)),  # 10
    (9.891, 1.767, None),
    (-16.098, 4.0, (1.5806, 60.08)),
    (-480.0, 0.2, None),
    (0.0, 0.4, (1.5233, 54.52)),
    (0.0, 1.0, None),  # 15
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 0.129, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (8.2978, -2.1422e-04, -2.7935e-07, 2.1609e-08, -5.8891e-10, 1.4327e-11, -1.4697e-13, 5.8811e-16, -1.9919e-18, 0.0),
    3: (3.5679, -2.2265e-04, 1.0342e-06, 4.0963e-09, 8.8149e-10, -4.9414e-11, 1.4867e-12, -2.0991e-14, 9.792e-17, 1.7569e-19),
    12: (6.0394, -2.146e-03, 3.8383e-05, -2.1124e-05, 6.2143e-06, -1.3309e-06, 1.8574e-07, -1.5374e-08, 6.8542e-10, -1.28e-11),
    13: (42.268, -1.4614e-03, -6.0096e-05, 3.2606e-05, -7.0854e-06, 9.3256e-07, -7.4808e-08, 3.5748e-09, -9.2939e-11, 1.0034e-12),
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
