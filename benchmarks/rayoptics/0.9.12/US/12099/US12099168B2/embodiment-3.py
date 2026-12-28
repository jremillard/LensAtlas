"""US12099168B2/embodiment-3: telephoto lens, 7 elements, 35.719 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 35.719 / 2.4
HALF_FIELD = 6.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.11720984, 8.0, (1.544, 55.96)),  # 1
    (-78.5967986, 0.347, None),
    (-174.3066327, 1.813, (1.635, 23.96)),
    (22.03350417, 1.702, None),
    (0.0, -0.849, None),  # 5: stop
    (12.82400791, 2.427, (1.544, 55.96)),
    (15.57402236, 6.707, None),
    (39.15865819, 1.814, (1.544, 55.96)),
    (24.17071636, 3.805, None),
    (-73.83616906, 2.591, (1.635, 23.96)),  # 10
    (-45.32676551, 5.141, None),
    (19.33035456, 2.37, (1.635, 23.96)),
    (34.57414711, 0.907, None),
    (-36.27292614, 1.023, (1.661, 20.36)),
    (-466.5593131, 0.1, None),  # 15
    (0.0, 0.3, (1.517, 64.17)),
    (0.0, 1.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.000000000000000007451641, -1.119316e-05, 2.028971e-07, -1.549266e-08, 6.011249e-10, -1.672284e-11, 2.228603e-13, -1.007034e-15, 0.0),
    2: (0.0000000000000003377707, -1.452375e-04, -3.057865e-05, 3.799775e-06, -1.869306e-07, 4.628376e-09, -5.771966e-11, 2.929955e-13, 0.0),
    3: (-0.00000000000000000000000000000603, -6.082029e-05, -5.087227e-05, 5.480919e-06, -2.481369e-07, 5.745458e-09, -6.848178e-11, 3.430828e-13, 0.0),
    4: (-1.959274, -2.984802e-04, 6.039452e-06, -9.947611e-07, 1.311542e-07, -6.029201e-09, 1.116321e-10, -6.948886e-13, 0.0),
    6: (-7.238568, -3.323631e-04, 6.350651e-05, -5.792259e-06, 2.759265e-07, -6.79369e-09, 6.864396e-11, 0.0, 0.0),
    7: (-0.4669745, -3.009734e-04, 6.180457e-05, -4.619694e-06, 7.183547e-08, 5.748986e-09, -2.651393e-10, 3.433839e-12, 0.0),
    8: (0.0000000000000000000000000000857, -6.28871e-05, 1.090062e-04, -1.513513e-05, 7.188022e-07, 1.700767e-09, -9.114866e-10, 1.359254e-11, 0.0),
    9: (-0.04043925, -2.038188e-04, 1.382253e-04, -1.988194e-05, 6.330161e-07, 6.278191e-08, -4.71993e-09, 8.035198e-11, 0.0),
    10: (-0.000000000002113485, -3.963819e-04, 1.176983e-04, -2.777445e-05, 2.661756e-06, -1.472358e-07, 8.367862e-09, -4.122174e-10, 8.390643e-12),
    11: (-0.0000000000000000000000003252534, 4.143431e-05, 9.85989e-05, -2.584442e-05, 2.800935e-06, -2.018314e-07, 1.278818e-08, -5.603857e-10, 1.047003e-11),
    12: (-0.00000000000132527, 6.064067e-04, 2.65532e-04, -4.084766e-05, 2.957223e-06, -1.242667e-07, 3.587298e-09, -5.4746e-11, 0.0),
    13: (-58.48309, 4.005819e-04, 2.548852e-04, -3.434651e-05, -1.781725e-07, 1.611674e-07, -5.89142e-09, 9.891621e-11, 0.0),
    14: (-0.00000000008074261, 8.181456e-03, -2.450047e-03, 3.060672e-04, -2.774042e-05, 1.731485e-06, -5.863833e-08, 7.827346e-10, 0.0),
    15: (-90.0, 1.352494e-02, -3.326356e-03, 3.954883e-04, -3.026509e-05, 1.583215e-06, -5.025789e-08, 6.996508e-10, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
