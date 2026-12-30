"""Mirror telescope for heat radiation and radar at once, 508 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5789, -9.414133e-10, 1.330177e-15, -1.777941e-19, 4.992598e-24),
    2: (-2.1952, -2.41471e-08, -2.694973e-11, -6.832912e-15, -3.041008e-18),
    3: (-1.6256, 3.55323e-08, -2.307166e-11, 4.22633e-16, -2.866938e-18),
    4: (-2.1952, -2.41471e-08, -2.694973e-11, -6.832912e-15, -3.041008e-18),
    5: (-0.9235, 1.722212e-06, 1.562672e-09, -1.615497e-12, 1.57902e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-569.96076, -215.50122, "mirror"),  # 1
    (176.10074, -4.86156, 2.4066),
    (511.27914, 4.86156, "mirror"),
    (176.10074, 80.29956, None),
    (38.1, 38.1, 2.4066),  # 5
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
