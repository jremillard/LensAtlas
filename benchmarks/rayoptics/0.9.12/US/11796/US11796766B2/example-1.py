"""US11796766B2/example-1: miniature camera lens, 7 elements, 4.79 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 4.79 / 1.7
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3625, None),  # 1: stop
    (2.3112, 0.6767, (1.5445, 55.98)),
    (5.7779, 0.2821, None),
    (3.4809, 0.272, (1.6612, 20.37)),
    (2.4726, 0.2866, None),  # 5
    (5.1708, 0.7032, (1.5445, 55.98)),
    (-9.0345, 0.4197, None),
    (-1.4464, 0.4, (1.6397, 23.53)),
    (-2.2335, 0.055, None),
    (1.9035, 0.47, (1.5445, 55.98)),  # 10
    (2.8398, 0.2231, None),
    (7.0077, 0.46, (1.5445, 55.98)),
    (7.6239, 0.4079, None),
    (2.4638, 0.485, (1.5348, 55.66)),
    (1.6183, 0.2788, None),  # 15
    (0.0, 0.21, (1.563, 51.3)),
    (0.0, 0.6462, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -6.44925e-03, 8.35016e-03, -1.30742e-02, 7.06688e-03, -2.07377e-03, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.15088e-02, 2.96526e-03, -2.70734e-03, -9.00808e-04, 1.31549e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.1299e-01, 3.4263e-02, 1.10201e-03, -5.05284e-03, 2.52716e-03, -3.52338e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.05741e-01, 3.439e-02, 1.66736e-04, -1.88722e-03, 8.53673e-04, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.72562e-02, 4.575e-03, -2.01691e-02, 1.69965e-02, -8.27479e-03, 1.72912e-03, 0.0, 0.0, 0.0),
    7: (0.0, -3.09171e-03, -6.05278e-03, 6.37976e-03, -6.7594e-03, 2.38736e-03, -2.73936e-04, 0.0, 0.0, 0.0),
    8: (-1.24388, 1.14207e-01, -1.33794e-01, 1.26001e-01, -6.91414e-02, 2.24296e-02, -3.86648e-03, 2.62107e-04, 0.0, 0.0),
    9: (0.0, 1.14402e-02, -1.68913e-02, 3.04889e-02, -1.77244e-02, 5.67614e-03, -1.02436e-03, 7.87612e-05, 0.0, 0.0),
    10: (-2.99575, -4.51921e-02, 1.27425e-02, -1.14498e-02, 9.43589e-03, -6.02375e-03, 2.34135e-03, -5.346e-04, 6.61723e-05, -3.38613e-06),
    11: (0.0, 3.75115e-02, -8.93125e-02, 6.11237e-02, -2.71937e-02, 7.81777e-03, -1.41309e-03, 1.53366e-04, -9.06759e-06, 2.22988e-07),
    12: (-1.0, 3.00581e-02, -4.61935e-02, 2.26465e-02, -6.82023e-03, 1.50806e-03, -2.48159e-04, 2.71379e-05, -1.67605e-06, 4.34054e-08),
    13: (-1.0, 1.62215e-02, -1.19626e-02, -1.50505e-04, 2.09493e-03, -8.24287e-04, 1.57775e-04, -1.6737e-05, 9.38069e-07, -2.16239e-08),
    14: (-2.16357, -1.37743e-01, 6.04107e-02, -1.93712e-02, 3.95729e-03, -4.60426e-04, 2.77135e-05, -6.71679e-07, -2.68612e-11, 2.5e-15),
    15: (-3.69547, -9.59832e-02, 4.68604e-02, -1.7566e-02, 4.53945e-03, -8.09218e-04, 9.65196e-05, -7.20997e-06, 3.01152e-07, -5.33533e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
