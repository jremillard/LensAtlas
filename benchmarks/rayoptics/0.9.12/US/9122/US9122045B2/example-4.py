"""US9122045B2/example-4: 14-element projection zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

# Only position 1 has an F-number and a field in the patent. The others use F/4 and 1 degree.
POSITIONS = {  # focal length, F-number, half field, d4, d9, d12, d14, d23, d27
    1: (1.0, 1.6, 26.0, 1.138, 0.658, 0.515, 0.18, 0.018, -0.006573),
    2: (1.37, 4.0, 1.0, 0.579, 0.544, 0.396, 0.591, 0.397, -0.009346),
    3: (1.7, 4.0, 1.0, 0.348, 0.072, 0.552, 0.867, 0.665, -0.010459),
}

ASPHERES = {  # K, then A3 to A16
    1: (
        -1.53673, 0.0, 3.0573e-01, 5.093e-01, -1.70481e00, 1.22061e00, 2.49676e00, -6.89944e00, 5.02017e00,
        5.0587e00, -1.14835e01, 4.99802e00, 4.12709e00, -4.7236e00, 1.31406e00,
    ),
    2: (
        170.33557, 0.0, 2.9874e-01, 5.2741e-01, -1.69981e00, -5.2628e-01, 1.41323e01, -3.68391e01, 3.38722e01,
        1.99925e01, -5.8689e01, 7.87608e00, 6.36347e01, -5.911e01, 1.68383e01,
    ),
}  # fmt: skip


def rows(d4, d9, d12, d14, d23, d27):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 27."""
    return [
        (-3.404, 0.178, (1.491, 57.58)),
        (-13.512, 0.623, None),
        (-2.203, 0.066, (1.618, 63.33)),
        (2.067, d4, None),
        (8.858, 0.182, (1.804, 46.57)),
        (-5.544, 0.007, None),
        (2.664, 0.322, (1.7205, 34.71)),
        (-3.216, 0.062, (1.8, 29.84)),
        (58.639, d9, None),
        (3.217, 0.353, (1.618, 63.33)),
        (-1.569, 0.057, (1.5673, 42.82)),
        (3.697, d12, None),
        (2.022, 0.157, (1.804, 46.57)),
        (28.437, d14, None),
        (-2.739, 0.05, (1.6477, 33.79)),
        (1.222, 0.102, None),
        (-6.101, 0.106, (1.8044, 39.59)),
        (-1.811, 0.064, None),
        (-0.882, 0.055, (1.7552, 27.51)),
        (1.934, 0.307, (1.6968, 55.53)),
        (-1.348, 0.223, None),
        (16.067, 0.194, (1.8, 29.84)),
        (-2.383, d23, None),
        (2.27, 0.276, (1.497, 81.61)),
        (-3.244, 0.572, None),
        (0.0, 1.035, (1.5163, 64.14)),
        (0.0, d27, None),
    ]


def focal_length(table, epd, angle):
    """The stop is not given: surface 1."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 1:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = focal_length(rows(*spaces), focal / f_number, angle)
print(json.dumps(out))
