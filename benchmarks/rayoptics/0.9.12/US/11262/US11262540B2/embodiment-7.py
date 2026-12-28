"""US11262540B2/embodiment-7: miniature camera lens, 8 elements, 5.32 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.32 / 1.55
HALF_FIELD = 23.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.911, 0.98, (1.545, 56.1)),  # 1
    (4.418, 0.03, None),
    (3.392, 0.683, (1.545, 56.1)),
    (-16.475, 0.114, None),
    (0.0, 0.043, None),  # 5: stop
    (-46.816, 0.16, (1.669, 19.5)),
    (2.214, 0.199, None),
    (3.785, 0.461, (1.639, 23.5)),
    (132.551, 0.435, None),
    (-21.491, 0.16, (1.65, 21.5)),  # 10
    (8.712, 0.142, None),
    (-44.889, 0.346, (1.672, 18.8)),
    (-13.328, 0.481, None),
    (3.748, 0.195, (1.544, 55.9)),
    (1.515, 0.18, None),  # 15
    (2.939, 0.434, (1.688, 18.7)),
    (2.004, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.29619, -3.4463e-03, 1.0872e-02, -7.6822e-03, 2.765e-03, -4.0325e-04, 0.0, 0.0, 0.0),
    2: (0.45805, 3.2884e-03, -3.1477e-03, 2.3344e-03, -5.0328e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.18563, -9.1374e-03, 3.4998e-03, 8.7197e-04, -4.2578e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, 2.892e-02, -1.3163e-02, -4.0372e-03, 4.952e-03, -1.4605e-03, 1.4177e-04, 0.0, 0.0),
    6: (-90.0, -1.6164e-02, 8.6334e-03, -4.6348e-02, 6.9534e-02, -3.5103e-02, 6.0059e-03, 0.0, 0.0),
    7: (-10.548, 5.1733e-02, -9.7889e-02, 1.6607e-02, 4.6548e-02, 2.589e-03, -7.864e-03, 0.0, 0.0),
    8: (-17.482, 1.816e-02, 3.0824e-02, -2.3577e-01, 2.6225e-01, -8.9463e-02, 4.374e-03, 0.0, 0.0),
    9: (90.0, -1.8922e-02, 6.7119e-02, -2.4892e-01, 2.8018e-01, -1.3636e-01, 1.8151e-02, 2.4829e-03, 0.0),
    10: (36.643, -7.1981e-02, -2.7462e-01, 3.0838e-01, -2.6693e-01, 8.2093e-02, 4.1255e-02, -2.0828e-02, 0.0),
    11: (17.836, -2.8384e-02, -1.3255e-01, 1.6948e-01, -9.9344e-02, 2.7386e-02, 2.7742e-03, -2.2156e-03, 0.0),
    12: (-50.0, -7.3197e-02, 1.2676e-01, -6.6003e-02, 1.5285e-02, 1.0886e-05, -5.2513e-04, 0.0, 0.0),
    13: (53.745, -1.1356e-01, 1.283e-01, -9.5037e-02, 5.5286e-02, -1.6691e-02, 1.8728e-03, 0.0, 0.0),
    14: (-6.0047, -3.9122e-01, 3.0048e-01, -1.9286e-01, 1.087e-01, -4.7081e-02, 1.1921e-02, -1.2166e-03, 0.0),
    15: (-6.8378, -3.8687e-01, 4.962e-01, -3.8201e-01, 1.7122e-01, -4.3978e-02, 5.9117e-03, -3.1991e-04, 0.0),
    16: (-90.0, -3.8899e-01, 6.4983e-01, -5.2621e-01, 2.4087e-01, -6.4934e-02, 1.013e-02, -8.3739e-04, 2.8008e-05),
    17: (-90.0, -3.0485e-01, 2.8636e-01, -1.0189e-01, -6.4814e-03, 1.6352e-02, -5.1361e-03, 6.9069e-04, -3.5209e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
