"""US11372213B2/embodiment-2: miniature camera lens, 5 elements, 3.172 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.172 / 2.2
HALF_FIELD = 37.9995

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.098, None),  # 1: stop
    (1.473, 0.464, (1.5439, 55.95)),
    (8.436, 0.042, None),
    (4.642, 0.241, (1.651, 21.49)),
    (2.749, 0.302, None),  # 5
    (3.986, 0.325, (1.651, 21.49)),
    (2.462, 0.143, None),
    (-6.655, 0.792, (1.5439, 55.95)),
    (-0.921, 0.278, None),
    (11.158, 0.405, (1.5352, 56.12)),  # 10
    (0.934, 0.43, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0806999, -1.18139e-02, -5.12626e-02, -7.45325e-01, 2.83689e+00, -4.57885e+00, 1.77612e+00, 9.6521e-01),
    3: (-86.3849, -5.84986e-01, 1.27161e+00, 1.65782e+00, -1.30477e+01, 1.9998e+01, -1.03933e+01, 8.90177e-01),
    4: (12.3834, -6.4679e-01, 1.72407e+00, 2.62777e+00, -1.74132e+01, 2.57302e+01, -1.15974e+01, -8.28581e-01),
    5: (2.67483, -2.84846e-01, 5.13854e-01, 3.66216e+00, -1.45646e+01, 2.1231e+01, -1.12087e+01, 2.51782e-01),
    6: (0.999699, -5.24335e-01, 4.16128e-01, -1.73417e+00, 8.44124e+00, -2.02801e+01, 2.43445e+01, -1.13781e+01),
    7: (4.30932, -3.63329e-01, -1.63441e-01, 8.70858e-01, -1.14236e+00, 4.07316e-01, 4.13502e-01, -3.16156e-01),
    8: (12.7695, 1.28999e-01, -5.43216e-01, 1.09455e+00, -1.13765e+00, 6.38138e-01, -1.39899e-01, -1.08097e-02),
    9: (-4.89947, -3.27037e-01, 5.17749e-01, -7.89793e-01, 9.59046e-01, -7.19521e-01, 3.11842e-01, -5.8537e-02),
    10: (-35.8273, -3.3136e-01, 6.19761e-02, 1.8879e-01, -2.23255e-01, 1.01876e-01, -1.70225e-02, 2.59219e-04),
    11: (-5.08263, -2.31991e-01, 1.7447e-01, -9.31793e-02, 3.12317e-02, -6.37504e-03, 7.18275e-04, -3.39039e-05),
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
