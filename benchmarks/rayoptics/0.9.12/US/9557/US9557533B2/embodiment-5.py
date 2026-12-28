"""US9557533B2/embodiment-5: wide-angle lens, 5 elements, 3.093 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.093 / 2
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.96726, 0.348735, (1.565, 58)),  # 1
    (4.63529, 0.046245, None),
    (0.0, 0.286974, None),  # 3: stop
    (-33.7622, 0.508366, (1.565, 58)),
    (-2.58414, 0.407255, None),  # 5
    (-0.89704, 0.340099, (1.65, 21.4)),
    (-1.09423, 0.05, None),
    (-7.6297, 0.948985, (1.565, 58)),
    (-1.4764, 0.50063, None),
    (-6.37848, 0.317812, (1.565, 54.5)),  # 10
    (1.86871, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.317202, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.799905, -5.86506e-02, 2.45141e-02, -1.94743e-01, 1.49974e-01, -1.70001e-02, -1.17111e-01),
    2: (9.508162, -2.01847e-02, -4.34688e-02, -1.23419e-01, 4.83008e-01, -9.35383e-01, 5.57579e-01),
    4: (50.0, -9.24282e-02, -8.33318e-02, 4.55566e-02, -4.76926e-01, 7.54173e-01, -7.68245e-01),
    5: (-22.549663, -2.50622e-01, 5.05485e-02, -8.11137e-02, -1.40739e-01, 2.5036e-01, -1.6644e-01),
    6: (-0.40798, 9.2407e-02, 8.37104e-03, 3.26026e-02, 3.72024e-02, -3.56015e-02, 4.03856e-02),
    7: (-1.078471, 7.45502e-02, -1.0242e-02, 9.62499e-03, 2.20977e-03, -9.68495e-03, 4.67709e-03),
    8: (-43.793037, -3.77545e-02, 1.09626e-02, -7.44444e-03, -6.9353e-04, 6.28811e-04, 2.25539e-05),
    9: (-0.432105, 2.01069e-02, 5.93556e-03, 1.89755e-03, 2.8435e-04, -1.66454e-04, 1.86947e-05),
    10: (-26.284287, -9.33066e-02, 2.72943e-02, -2.33288e-03, -2.21697e-04, 3.43707e-05, -3.78787e-06),
    11: (-6.508799, -3.82167e-02, 6.33388e-03, -5.30397e-04, 5.15219e-06, 1.61329e-06, -1.80627e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
