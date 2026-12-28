"""US9482848B2/embodiment-5: miniature camera lens, 5 elements, 3.669 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.669 / 2
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.218494, None),  # 1: stop
    (1.56939, 0.733314, (1.535, 56.3)),
    (5.26564, 0.194923, None),
    (-2.86275, 0.2, (1.64, 23.8)),
    (-4.49636, 0.05, None),  # 5
    (2.5358, 0.268849, (1.64, 23.8)),
    (2.52989, 0.420648, None),
    (-7.02583, 0.65728, (1.565, 58)),
    (-0.97514, 0.241117, None),
    (-3.46232, 0.248958, (1.514, 56.8)),  # 10
    (1.3597, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.622022, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.493501, 1.82924e-01, -1.09512e-01, 8.05614e-03, 4.46936e-02, -1.53185e-02, -2.49485e-02),
    3: (20.866584, -8.75296e-02, -1.1967e-01, -4.6858e-02, 3.68546e-02, 7.49997e-02, -5.8086e-02),
    4: (-38.099012, -6.12999e-02, -7.19425e-03, -4.36947e-02, 2.98782e-02, 6.8003e-02, -4.19926e-02),
    5: (-35.490591, 4.79289e-02, 1.84519e-02, 4.06689e-02, -2.26558e-02, -7.24243e-02, 2.88184e-02),
    6: (-22.977698, -1.22478e-01, 2.18862e-02, -6.01753e-02, -1.16171e-03, 2.94108e-02, -8.99696e-03),
    7: (-13.717939, -9.56961e-02, -2.73039e-02, 2.774e-02, -1.12956e-02, -2.23347e-02, 4.38404e-02),
    8: (22.131655, 4.39987e-02, 1.26775e-02, -3.07891e-02, -3.26946e-03, 8.69795e-03, -1.13556e-03),
    9: (-4.194096, -9.30113e-03, 1.42308e-02, 8.114e-03, -8.78969e-05, -4.33889e-03, 7.55254e-04),
    10: (-50.0, -8.62473e-02, -2.47229e-02, 3.70766e-03, 4.7693e-03, 2.18187e-03, -2.03594e-03),
    11: (-11.209775, -8.52075e-02, 1.52465e-02, -2.33738e-03, -2.55997e-05, 4.66714e-05, -2.44408e-05),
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
