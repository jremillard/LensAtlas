"""Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, second four-mirror example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.7  # no value depends on it
DISTANCE = 142.809  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.55643, -2.269613082257e-08, -9.043706072685e-13, 1.288910457562e-17, -1.265943925006e-20, 1.897808926864e-24),
    4: (-1.9344, -6.359909842683e-06, -3.570367762141e-08, 9.202040134423e-11, -6.123361262297e-13, 1.21740713942e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-111.963, -74.677, "mirror"),  # 1
    (-26.787, 180.415, "mirror"),
    (-120.101, -90.363, "mirror"),
    (20.209, 8370.089, "mirror"),  # 4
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
