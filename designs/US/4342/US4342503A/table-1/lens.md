# Two-element catadioptric telescope, f/2.5

- lens: US4342503A/table-1
- source: US4342503A
- example: Table I (FIG. 7)
- type: telescope, mirrors and lenses
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 1.5
- wavelength_um: 0.365 to 1.014
- reading: AI

## Description

A Cassegrain telescope by David Shafer made of only two thin glass shells. Light passes through
the front shell, enters the rear shell and is reflected at its silvered back (the primary
mirror). It returns to the front shell, enters it from behind and is reflected at a silvered spot
in the middle of its front surface (the secondary mirror). It then leaves the front shell and goes
through a hole in the rear shell to the image, which lies just behind it.

Each glass surface is used two or three times, so this is a test of folded paths, mirrors
with glass in front of them and a central obscuration.

![FIG. 7](../figures/fig-7.png)

## Conventions

- The patent uses "units" without a size. This file keeps them. Treat 1 unit as 1 mm.
- A radius is positive if its center of curvature is to the right. Light enters from the left.
- In the path table, thickness is negative where light travels to the left, and the materials
  are those that the light enters.
- Asphere: departure from the base sphere, A4 y⁴ + A6 y⁶ + A8 y⁸ + A10 y¹⁰.

## System

- Object at infinity.
- Stop: surface 1, marked in FIG. 7.
- Entrance pupil diameter 4.04. It is the focal length of the table, 10.10, divided by the F-number,
  2.5.
- Obscuration: a centered disk with half the diameter of the entrance pupil. The patent gives 25% of
  the area.
- Half field: 1.5 degrees.
- Wavelengths: 0.365, 0.45, 0.5876, 0.75, 1.014 um. The main one is 0.5876 um. The patent gives the
  range from 0.3650 to 1.014 um. For the spots use the five with equal weight.
- Image plane: see `image`. For the spots and the distortion, use the plane where the diameter
  that holds 80% of the rays is smallest on the axis. The patent does not say which plane or
  which wavelength weights it used.

## Prescription

The path of the light:

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.9726 | 0.1244 | BK7 | surface 36, stop, asphere |
| 2 | -10.2851 | 3.2261 | air | surface 38 |
| 3 | -15.5658 | 0.2489 | BK7 | surface 42 |
| 4 | -10.1143 | -0.2489 | mirror | surface 44, asphere |
| 5 | -15.5658 | -3.2261 | air | surface 42 |
| 6 | -10.2851 | -0.1244 | BK7 | surface 38 |
| 7 | -5.9726 | 0.1244 | mirror | surface 36, asphere |
| 8 | -10.2851 | 3.4809 | air | surface 38; to the image, 3.2261 + 0.2489 + 0.0059, through the hole |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.9920E-03 | 6.7279E-04 | -1.4995E-04 | 1.1729E-05 |
| 4 | 0 | -1.4761E-04 | 1.0064E-05 | -1.4115E-06 | 8.2068E-08 |
| 7 | 0 | -2.9920E-03 | 6.7279E-04 | -1.4995E-04 | 1.1729E-05 |

It follows from what is printed, the two elements and their distance:

| surface in the patent | radius | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 36, front of element 34 | -5.9726 | -2.9920E-03 | 6.7279E-04 | -1.4995E-04 | 1.1729E-05 |
| 38, back of element 34 | -10.2851 |  |  |  |  |
| 42, front of element 40 | -15.5658 |  |  |  |  |
| 44, back of element 40 | -10.1143 | -1.4761E-04 | 1.0064E-05 | -1.4115E-06 | 8.2068E-08 |

Element 34 is 0.1244 thick and element 40 is 0.2489 thick. They are 3.2261 apart. Both are
Schott BK-7.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| length_ratio | length from surface 36 to the image at the printed back focus, over the focal length |  | 0.36 |  | 0.005 | printed | description of FIG. 7 |
| image | distance of the image behind surface 44 | best focus on the axis, see System | 0.0059 | units | 0.01 | printed | Table I, back focus |
| d80_axis | diameter with 80% of the rays over the focal length | 0 deg | 24 | arcsec | 3 | printed | text, "80% of the energy" |
| d80_field | diameter with 80% of the rays over the focal length, largest | 0, 0.75 and 1.5 deg | 40 | arcsec | 7 | printed | text, "over the entire field" |
| distortion | distortion, image height of a small angle scaled by the tangent as reference, at the best focus | 1.5 deg | 0.08 | % | 0.02 | printed | text |

## Printed but not compared

- "About 12 arc seconds is due to lateral color": not defined closely enough.

## Notes

- The patent does not print the focal length as a number. "System length only 36% of the focal
  length" gives about 10 units.
- The patent speaks of energy, which may include diffraction. Counting rays leaves that out.
- **Likely mistake in the source:** the table brings the light to a focus about 0.12 units short
  of the printed back focus. That is the thickness of the front element, 0.1244. The author may
  have counted the last distance from surface 36 instead of surface 38. Expect `image` to fail.
- `image` is the best focus of the rays that pass the obscuration. The paraxial focus lies another
  0.13 units closer and no light reaches it. A first version of this file used the paraxial focus.
- `d80_axis` is very sensitive: moving the image plane by 0.001 units changes it by 3 to 5 arc
  seconds.
- A second AI compared the numbers with the source and found no mistake.
