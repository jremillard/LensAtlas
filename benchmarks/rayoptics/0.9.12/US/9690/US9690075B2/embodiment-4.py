"""US9690075B2/embodiment-4: wide-angle lens, 6 elements, 3.293 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.293 / 2.4
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.00684, None),  # 1: stop
    (3.97578, 0.483259, (1.565, 58)),
    (-11.5295, 0.344813, None),
    (-1.42731, 0.23, (1.65, 21.4)),
    (-2.3358, 0.05, None),  # 5
    (3.02225, 0.628311, (1.565, 58)),
    (-16.0061, 0.05, None),
    (25.50234, 0.326887, (1.565, 58)),
    (46.1488, 0.566853, None),
    (38.69807, 0.5829, (1.607, 26.6)),  # 10
    (-1.58063, 0.473791, None),
    (-1.76233, 0.402823, (1.65, 21.4)),
    (3.23819, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.116018, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (4.055623, -5.377e-02, -1.35996e-02, -3.62743e-02, -1.88346e-02, 0.0, 0.0),
    3: (28.821253, -7.34739e-02, -8.79962e-02, 5.61642e-02, -8.63993e-02, 0.0, 0.0),
    4: (0.486642, 1.87624e-01, -2.79912e-01, 2.86997e-01, -1.69451e-01, 0.0, 0.0),
    5: (-3.085723, 3.34216e-02, -6.6814e-02, 4.73396e-02, -2.6055e-02, 0.0, 0.0),
    6: (-31.51925, 3.90152e-04, -1.77561e-02, 1.06212e-03, -3.8182e-03, 0.0, 0.0),
    7: (48.960235, -4.68979e-02, -3.1899e-03, 5.24508e-05, -2.04625e-03, 0.0, 0.0),
    8: (-25.911874, 2.1815e-03, 1.55065e-03, 6.7479e-04, -2.6029e-04, 0.0, 0.0),
    9: (-50.0, 5.13773e-03, 1.88969e-03, 4.27282e-04, -8.95322e-04, 0.0, 0.0),
    10: (-50.0, -7.14985e-02, 1.22018e-02, -7.84665e-04, -2.40109e-04, -1.76769e-05, -4.16118e-05),
    11: (-0.767309, 1.7714e-02, 8.80222e-04, 1.03814e-03, 1.40165e-04, -8.77338e-06, -2.16103e-05),
    12: (-0.008001, 3.69278e-02, 1.00995e-02, -1.01854e-02, 1.83712e-03, 3.65006e-04, -8.98571e-05),
    13: (-10.337418, -1.60135e-02, 6.56862e-04, -2.05268e-05, -2.72275e-06, -1.51322e-07, -1.92028e-09),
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
