"""US9442275B2/embodiment-5: wide-angle lens, 6 elements, 3.842 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.842 / 2
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.26295, None),  # 1: stop
    (2.01931, 0.317102, (1.55, 56.5)),
    (3.79637, 0.245046, None),
    (4.49227, 0.339076, (1.565, 58)),
    (6.78379, 0.253031, None),  # 5
    (-7.30029, 0.2, (1.65, 21.4)),
    (-11.3279, 0.05, None),
    (3.6091, 0.319568, (1.565, 58)),
    (3.94566, 0.233369, None),
    (-6.76408, 1.713261, (1.565, 58)),  # 10
    (-1.03668, 0.05, None),
    (-168.766, 0.880727, (1.583, 30.2)),
    (1.13569, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.471979, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.49675, -1.26891e-02, 7.51885e-03, -1.08733e-02, 6.20743e-03, 0.0, 0.0),
    3: (8.845484, -1.84995e-02, 4.67945e-03, -1.69093e-03, 2.45638e-03, 0.0, 0.0),
    4: (-32.22723, -5.26836e-03, -1.65236e-02, -3.54862e-04, 3.11203e-03, 0.0, 0.0),
    5: (33.553729, -8.69449e-02, -1.78191e-02, -1.67474e-02, 6.63913e-03, 0.0, 0.0),
    6: (-50.0, -1.29953e-02, -4.60947e-02, -8.0625e-03, 3.78945e-03, 0.0, 0.0),
    7: (15.257078, 2.73454e-02, 1.36909e-02, -1.38508e-02, 3.88053e-03, 0.0, 0.0),
    8: (-30.418957, -2.51111e-02, -1.76745e-02, 1.97043e-02, -9.08503e-03, 0.0, 0.0),
    9: (-15.8966, -2.11592e-02, -2.13423e-02, 8.6675e-03, -2.75244e-03, 0.0, 0.0),
    10: (-50.0, -6.0418e-03, 8.62126e-03, -1.9341e-02, 2.43783e-03, 3.01156e-03, -6.9509e-04),
    11: (-3.238257, -4.13531e-02, 3.88102e-04, -9.71616e-05, -1.14095e-04, -8.37633e-05, 3.79482e-05),
    12: (50.0, -2.10233e-02, -1.08215e-02, 5.6033e-05, 4.67198e-04, 9.45332e-05, -3.47178e-05),
    13: (-6.001459, -1.47349e-02, 3.19715e-04, 3.4365e-05, -4.71066e-06, -7.13396e-08, 3.44204e-09),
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
