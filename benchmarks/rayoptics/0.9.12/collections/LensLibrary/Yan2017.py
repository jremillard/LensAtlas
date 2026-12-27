"""LensLibrary/Yan2017: fisheye zoom lens of 180 deg at three positions. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
STOP = 11
START = 300.0  # length of the chief ray in front of the entrance pupil
POSITIONS = {1: (24.985, 38.0), 2: (17.3, 40.791), 3: (2.009, 50.463)}  # d8, d20

ASPHERES = {  # K, A4 to A12
    3: (-0.183, -2.772e-06, 1.76e-08, -1.188e-10, 3.339e-13, -4.16e-16),
    12: (0.0, -2.944e-05, -6.658e-08, 2.457e-10, 0.0, 0.0),
}


def build(d8, d20):
    rows = [  # radius (0 is flat), thickness, Schott glass
        (97.0, 5.0, None),
        (92.031, 2.237, "N-LAK34"),
        (17.647, 22.819, None),
        (-43.924, 1.999, "N-PSK53A"),
        (25.754, 6.788, "SF6"),
        (245.219, 4.811, None),
        (-23.732, 8.001, "N-LASF45"),
        (-34.205, d8, None),
        (21.396, 2.0, "N-SSK8"),
        (40.422, 5.122, None),
        (0.0, 0.964, None),  # stop
        (175.333, 0.976, "N-LAK10"),
        (43.311, 0.0, None),
        (29.529, 7.749, "N-BK10"),
        (-10.137, 0.999, "N-LASF44"),
        (-41.349, 2.504, "SF2"),
        (-13.753, 0.0, None),
        (-147.83, 3.0, "N-PK52A"),
        (-16.121, 2.0, "SF6"),
        (-36.9, d20, None),
    ]
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *((glass, "Schott") if glass else ())])
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            profile = EvenPolynomial(r=radius, cc=conic, coefs=[0.0, *terms])  # from r^2
            # At steep incidence the default iteration leaves the surface. The package's other
            # one starts from the intersection with the conic.
            profile.intersect = profile.intersect_scipy
            sm.ifcs[i].profile = profile
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def chief_height(opm, half_field):
    """Image height of the ray through the center of the stop, followed out from the axis."""
    sm = opm["seq_model"]
    pupil_z = 10.0 + opm["analysis_results"]["parax_data"].fod.enp_dist
    sm.gaps[0].thi = 10.0
    opm.update_model()

    def shoot(angle, v):
        a = math.radians(angle)
        direction = np.array([0.0, math.sin(a), math.cos(a)])
        across = np.array([0.0, math.cos(a), -math.sin(a)])
        start = np.array([0.0, 0.0, pupil_z]) + v * across - START * direction
        return trace.trace(sm, start, direction, D_NM, intersect_obj=False)[0]

    v = 0.0
    for angle in np.linspace(1.0, half_field, 90):
        for _ in range(40):
            miss = shoot(angle, v)[STOP][0][1]
            if abs(miss) < 1e-10:
                break
            step = miss / ((shoot(angle, v + 1e-6)[STOP][0][1] - miss) / 1e-6)
            v -= max(-2.0, min(2.0, step))
    ray = shoot(half_field, v)
    assert abs(ray[STOP][0][1]) < 1e-8
    return abs(float(ray[-1][0][1]))


out = {}
for position, spaces in POSITIONS.items():
    opm = build(*spaces)
    data = opm["analysis_results"]["parax_data"].fod
    out[f"f_{position}"], out[f"bf_{position}"] = float(data.efl), float(data.bfl)
    if position == 1:
        out["zemax_f"], out["zemax_bf"] = float(abs(data.efl)), float(data.bfl)
    out[f"ih_{position}"] = chief_height(opm, 90.0)
print(json.dumps(out))
