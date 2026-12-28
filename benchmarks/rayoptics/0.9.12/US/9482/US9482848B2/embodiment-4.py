"""US9482848B2/embodiment-4: miniature camera lens, 5 elements, 3.669 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.669 / 1.8
HALF_FIELD = 38.0002

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.392204, None),  # 1: stop
    (1.47246, 0.56823, (1.565, 58)),
    (4.22322, 0.2571, None),
    (-2.17607, 0.2, (1.65, 21.4)),
    (-3.74148, 0.05, None),  # 5
    (1.74843, 0.2, (1.65, 21.4)),
    (2.17049, 0.42271, None),
    (-2.96336, 0.734666, (1.565, 58)),
    (-1.07904, 0.34827, None),
    (-2.69019, 0.30993, (1.53, 55.8)),  # 10
    (2.86593, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.659092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.144178, -3.09417e-03, 2.90501e-02, -6.50462e-02, 4.94657e-02, -1.40567e-03, -2.5502e-02),
    3: (-4.741471, -1.03313e-02, -5.76975e-02, 2.6574e-02, -2.74563e-02, -1.3765e-02, 1.54939e-02),
    4: (-24.808439, 1.88515e-02, 1.11508e-02, 5.11714e-02, -2.90948e-02, -3.50726e-02, 4.52172e-02),
    5: (4.480905, 1.08214e-01, 3.34387e-02, -2.20838e-02, 4.2087e-02, 3.3916e-03, -5.62364e-02),
    6: (-11.48824, -1.36116e-01, -1.08349e-01, -7.06977e-02, -3.83029e-02, 1.33994e-01, -5.05373e-02),
    7: (-1.768303, -1.37853e-01, -1.43947e-01, 1.17547e-01, -9.06723e-03, -5.38319e-02, 7.57387e-02),
    8: (1.452197, -7.42195e-02, 4.2057e-02, 2.13734e-02, 1.84734e-01, -2.64744e-01, 9.65401e-02),
    9: (-2.35283, -8.8353e-02, 1.20653e-02, -4.02883e-03, 1.28522e-03, -2.70673e-05, 3.21213e-05),
    10: (-50.0, -2.65408e-02, 6.71431e-03, -6.17951e-03, 2.07124e-03, -2.83773e-04, 1.16294e-05),
    11: (-5.052214, -2.53007e-02, 3.76908e-03, -5.44226e-04, 1.60264e-05, 3.90835e-06, -3.23128e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
